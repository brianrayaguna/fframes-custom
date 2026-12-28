#!/usr/bin/env bash
# Exercise the public recipes against two disposable repositories, without network access.
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 GIT_ALLOW_PROTOCOL=file
export GIT_AUTHOR_NAME=Test GIT_AUTHOR_EMAIL=test@example.org
export GIT_COMMITTER_NAME=$GIT_AUTHOR_NAME GIT_COMMITTER_EMAIL=$GIT_AUTHOR_EMAIL
git init -q -b main "$tmp/source"
echo base > "$tmp/source/core"
git -C "$tmp/source" add core
git -C "$tmp/source" commit -qm base
git clone -q "$tmp/source" "$tmp/custom"
mkdir "$tmp/custom/scripts"
cp justfile "$tmp/custom/"
cp scripts/upstream*.sh "$tmp/custom/scripts/"
cd "$tmp/custom"
echo custom > core
git add .
git commit -qm custom
before=$(git rev-parse HEAD)

reject_sync() {
    if just upstream-sync > "$tmp/rejection.log" 2>&1; then
        echo "Expected sync to refuse $1" >&2
        exit 1
    fi
    test "$(git rev-parse HEAD)" = "$before"
    test ! -e .git/MERGE_HEAD
}

echo engine > ../source/renderer
git -C ../source add renderer
git -C ../source commit -qm renderer
just upstream-status | grep renderer
just upstream-diff | grep renderer
test "$(git rev-parse HEAD)" = "$before"
git switch -qc topic
reject_sync 'another branch'
git switch -q main
echo pending > core
reject_sync 'tracked work'
test "$(cat core)" = pending
echo custom > core
touch local
reject_sync 'untracked work'
mv local ../local
just upstream-sync
test "$(cat core)" = custom
test "$(cat renderer)" = engine
test "$(git rev-parse HEAD^1)" = "$before"
test "$(git rev-parse HEAD^2)" = "$(git -C ../source rev-parse HEAD)"
before=$(git rev-parse HEAD)
just upstream-sync
test "$(git rev-parse HEAD)" = "$before"

mkdir ../source/examples
touch ../source/examples/demo
git -C ../source add examples
git -C ../source commit -qm demo
reject_sync 'restored demos'
test ! -e examples
git -C ../source rm -q examples/demo
echo upstream > ../source/core
git -C ../source commit -qam conflict
reject_sync 'conflicting changes'
test "$(cat core)" = custom
test -z "$(git status --porcelain)"
echo "Upstream sync tests passed."
