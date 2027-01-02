/* Jalankan dengan node --test pada lingkungan yang menyediakan Puppeteer. */
const { test } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const { tmpdir } = require("node:os");
const puppeteer = require("puppeteer");

const index = {
  files: {
    Pilihan: ["ready/jam.png"],
    Musik: ["audio/tema.wav", "audio/duet.wav"],
    Efek: ["audio/tik.wav", "audio/lama.wav", "audio/lagi.wav"],
    Properti: ["ready/jam.png"],
    Ikon: Array.from({ length: 25 }, (_, i) => "icons/k" + i + ".svg"),
  },
  audio: {
    "audio/tema.wav": {
      id: "tema-bas",
      tags: ["gembira"],
      group: "Pagi",
      status: "siap",
      license: "CC BY 4.0",
      duration: 30,
      bpm: 96,
      loop: true,
      credit: "Uji",
      credit_text: "Uji · https://example.org/tema · CC BY 4.0",
      page: "https://example.org/tema",
      projects: ["episode-kopi"],
    },
    "audio/duet.wav": {
      tags: ["gembira"],
      license: "CC0 1.0",
      duration: 10,
      bpm: 110,
      status: "tinjau",
      note: "Periksa sumber",
      credit: "Draf sementara",
      page: "javascript:alert(1)",
    },
    "audio/lagi.wav": { status: "siap", projects: ["proyek-uji"] },
    "audio/tik.wav": {
      id: "tik",
      accent: 0,
      duration: 0.48,
      license: "Orisinal",
      status: "siap",
    },
  },
  details: {
    "audio/tema.wav": { profile: "flofarana", quality: "lulus" },
    "icons/k0.svg": { profile: "bersama", aliases: ["icons/nama-lain.svg"] },
  },
  visual: {
    "ready/jam.png": {
      tags: ["dinding"],
      usage: "<b>jam</b>",
      page: "../rahasia",
    },
  },
};

test("katalog lokal menyaring aset bertag dan menjaga status yang belum diperiksa", async t => {
  const temp = fs.mkdtempSync(path.join(tmpdir(), "katalog-"));
  t.after(() => fs.rmSync(temp, { recursive: true, force: true }));
  const pagePath = path.join(temp, "katalog.html");
  const template = fs.readFileSync(
    path.resolve(__dirname, "../catalog.html"),
    "utf8"
  );
  fs.writeFileSync(
    pagePath,
    template.replace("ASSET_INDEX", () =>
      JSON.stringify(index).replaceAll("<", "\\u003c")
    )
  );
  // Dua WAV hening untuk memeriksa pratinjau lokal tanpa menyalakan suara.
  const silence = Buffer.alloc(44 + 80000);
  silence.write("RIFF");
  silence.writeUInt32LE(silence.length - 8, 4);
  silence.write("WAVEfmt ", 8);
  silence.writeUInt32LE(16, 16);
  silence.writeUInt16LE(1, 20);
  silence.writeUInt16LE(1, 22);
  silence.writeUInt32LE(8000, 24);
  silence.writeUInt32LE(16000, 28);
  silence.writeUInt16LE(2, 32);
  silence.writeUInt16LE(16, 34);
  silence.write("data", 36);
  silence.writeUInt32LE(80000, 40);
  fs.mkdirSync(path.join(temp, "audio"));
  for (const file of ["tema.wav", "duet.wav"])
    fs.writeFileSync(path.join(temp, "audio", file), silence);
  const browser = await puppeteer.launch({
    headless: "shell",
    args: ["--disable-background-networking"],
  });
  t.after(() => browser.close());
  const page = await browser.newPage();
  const errors = [];
  page.on("pageerror", err => errors.push(err.message));
  page.on("request", req => {
    if (/^https?:/.test(req.url())) errors.push(req.url());
  });
  await page.goto(pathToFileURL(pagePath).href);

  const rows = () =>
    page.$$eval("article", cards => cards.map(c => c.textContent));
  const input = (selector, value) =>
    page.$eval(
      selector,
      (el, v) => {
        el.value = v;
        el.dispatchEvent(new Event("input", { bubbles: true }));
      },
      value
    );
  await input("#profile", "flofarana");
  assert.equal((await rows()).length, 1);
  assert.match((await rows())[0], /Flofarana · Lulus uji teknis/);
  await input("#quality", "belum");
  assert.deepEqual(await rows(), []);
  await page.click("#reset");
  await input("#query", "nama-lain");
  assert.equal((await rows()).length, 1);
  assert.match((await rows())[0], /k0.svg/);
  await input("#query", "Gembira");
  assert.equal(
    (await rows()).length,
    2,
    "kata kunci mencari tag pada semua kategori"
  );
  const playing = await page.$$eval("audio", async players => {
    for (const player of players) {
      player.muted = true;
      await player.play();
    }
    return players.map(player => !player.paused);
  });
  assert.deepEqual(
    playing,
    [false, true],
    "suara pertama berhenti saat suara kedua diputar"
  );
  await input("#license", "CC0 1.0");
  assert.match((await rows()).join(), /Periksa sumber/);
  assert.doesNotMatch((await rows()).join(), /Salin kredit/);
  assert.equal((await rows()).length, 1);
  assert.equal(
    await page.$$eval("a[href^='javascript:']", links => links.length),
    0
  );
  await input("#license", "");
  await input("#status", "siap");
  assert.equal((await rows()).length, 1);
  assert.match((await rows())[0], /episode-kopi/);
  assert.match((await rows())[0], /Pagi/);
  assert.match((await rows())[0], /Salin kredit/);
  assert.ok((await rows())[0].includes("https://example.org/tema"));
  assert.equal(await page.$$eval("audio", nodes => nodes.length), 1);
  await input("#status", "");
  await page.click("#advanced");
  await input("#bpm-min", "96");
  await input("#bpm-max", "96");
  assert.match((await rows())[0], /tema/);
  assert.equal((await rows()).length, 1);
  await input("#duration-max", "29");
  assert.deepEqual(await rows(), []);
  await page.click("#reset");
  await input("#query", "dinding");
  assert.equal((await rows()).length, 1, "aset pilihan tidak muncul ganda");
  assert.match((await rows())[0], /<b>jam<\/b>/);
  assert.equal(await page.$$eval("a[href^='../']", links => links.length), 0);
  await input("#query", "");
  await input("#duration-min", "0");
  await input("#duration-max", "0.48");
  assert.equal((await rows()).length, 1, "durasi kosong tidak dianggap 0");
  assert.match((await rows())[0], /Aksen 0/);
  await page.click("#reset");
  await input("#query", "proyek-uji");
  assert.equal((await rows()).length, 1);
  assert.match(
    (await rows())[0],
    /Tinjau/,
    "lisensi kosong tetap perlu diperiksa"
  );
  await input("#query", "lama.wav");
  assert.match((await rows())[0], /Tinjau/);
  await input("#query", "");
  await page.$$eval("nav button", buttons =>
    buttons.find(b => b.textContent.includes("Ikon")).click()
  );
  assert.equal((await rows()).length, 24);
  await page.click("#next");
  assert.equal((await rows()).length, 1);
  await page.setViewport({ width: 360, height: 760 });
  assert.equal(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= window.innerWidth
    ),
    true
  );
  assert.deepEqual(errors, []);
});

// Opsional, gunakan hasil katalog produksi di Mac tanpa mengubahnya.
if (process.env.FFRAMES_CATALOG) {
  test("katalog produksi membuka pratinjau dan kredit secara luring", async t => {
    const browser = await puppeteer.launch({
      headless: "shell",
      args: ["--disable-background-networking"],
    });
    t.after(() => browser.close());
    const page = await browser.newPage();
    const errors = [];
    page.on("pageerror", err => errors.push(err.message));
    page.on("request", req => {
      if (/^https?:/.test(req.url())) errors.push(req.url());
    });
    await page.setViewport({ width: 1440, height: 900 });
    await page.goto(pathToFileURL(process.env.FFRAMES_CATALOG).href);
    const results = async query => {
      await page.$eval(
        "#query",
        (el, text) => {
          el.value = text;
          el.dispatchEvent(new Event("input"));
        },
        query
      );
      return page.$$eval("article", nodes =>
        nodes.map(node => node.textContent).join(" ")
      );
    };
    const music = await results("music-discovery");
    assert.match(music, /Scott Buckley/);
    assert.ok(music.includes("https://creativecommons.org/licenses/by/4.0/"));
    assert.match(await results("selat-bas.wav"), /96 BPM/);
    assert.match(await results("sfx-tick"), /Aksen 0,01/);
    const old = await results("kain.mp3");
    assert.match(old, /CC0 1.0/);
    assert.match(old, /IENBA/);
    assert.match(await results("properti-kaca-pembesar"), /Bioicons/);
    await page.$eval("article img", img => img.decode());
    assert.match(await results("musik-jejak-utuh"), /96 BPM/);
    await results("karakter.png");
    await page.$eval("article img", img => img.decode());
    await page.setViewport({ width: 375, height: 810 });
    await results("");
    for (const category of ["Musik", "Efek", "Suasana", "Hypoverum", "Ikon"]) {
      await page.$$eval(
        "nav button",
        (buttons, name) => buttons.find(b => b.dataset.key === name).click(),
        category
      );
      assert.ok((await page.$$("article")).length > 0, category);
      assert.equal(
        await page.evaluate(
          () => document.documentElement.scrollWidth <= window.innerWidth
        ),
        true,
        category
      );
    }
    assert.deepEqual(errors, []);
  });
}
