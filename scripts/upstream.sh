#!/usr/bin/env bash
set -euo pipefail

if [[ $1 == sync ]]; then
    changes=$(git status --porcelain --untracked-files=all)
    if [[ $(git branch --show-current) != main || -n $changes ]]; then
        echo "Pindah ke main dan simpan semua perubahan lokal sebelum sinkronisasi." >&2
        exit 1
    fi
fi

git fetch --no-tags origin refs/heads/main:refs/remotes/origin/main
upstream=$(git rev-parse refs/remotes/origin/main)
case "$1" in
    status)
        git rev-list --left-right --count "HEAD...$upstream" |
            awk '{print "Commit lokal:", $1, "| Commit baru dari origin/main:", $2}'
        git log --oneline "HEAD..$upstream"
        ;;
    diff)
        git diff "HEAD...$upstream"
        ;;
    sync)
        # Preview the actual merge tree. Leave the index and working files alone on conflicts.
        if ! tree=$(git merge-tree --write-tree HEAD "$upstream"); then
            echo "Periksa konflik sebelum menggabungkan origin/main." >&2
            echo "$tree" >&2
            exit 1
        fi
        excluded=$(git ls-tree --name-only "$tree" -- examples landing landing-worker e2e render-bench projects)
        if [[ -n $excluded ]]; then
            echo "Periksa direktori yang tidak boleh masuk ke repo produksi:" >&2
            echo "$excluded" >&2
            exit 1
        fi
        git merge --no-ff --no-overwrite-ignore -m "Merge origin/main at ${upstream:0:12}" "$upstream"
        ;;
    *) exit 2 ;;
esac
