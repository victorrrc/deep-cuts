// Plays the built page in a real browser, the way a guest would.
// Run: PLAYWRIGHT=/path/to/playwright CHROME=/path/to/chromium AXE=/path/to/axe.min.js node tools/play.test.js [folder for pictures]
// PLAYWRIGHT defaults to the installed package. CHROME and AXE are optional.
const http = require('http'), fs = require('fs'), path = require('path');
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const ROOT = path.join(__dirname, '..'), OUT = process.argv[2];
let bad = 0, now;
const check = (ok, name) => { console.log(`${ok ? 'ok  ' : 'FAIL'} ${name}`); if (!ok) bad++; };

(async () => {
  const srv = http.createServer((q, r) => { const f = path.join(ROOT, path.normalize(q.url.split('?')[0]).replace(/\/$/, '/index.html'));
    if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.statusCode = 404; return r.end(); }
    r.setHeader('content-type', f.endsWith('.js') ? 'text/javascript' : f.endsWith('.png') ? 'image/png' : 'text/html; charset=utf-8'); r.end(fs.readFileSync(f)); });
  await new Promise(k => srv.listen(0, k));
  const url = `http://localhost:${srv.address().port}/`;
  const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const open = async (opt = {}) => {
    const c = await b.newContext({ viewport: { width: 390, height: 844 }, ...opt });
    await c.route(/fonts\.(googleapis|gstatic)/, r => r.abort());
    const p = await c.newPage(); p.errors = []; p.on('pageerror', e => p.errors.push(e.message));
    p.setDefaultTimeout(8000); await p.goto(url); await p.waitForSelector('#g'); now = p; return p;
  };
  const roll = async (p, g) => { await p.fill('#g', g); await p.click('#f button'); };
  const next = async p => { await p.waitForSelector('#nx', { timeout: 15000 }); await p.waitForTimeout(300); await p.click('#nx'); };
  const scan = async (p, name) => { if (!process.env.AXE) return;
    await p.waitForTimeout(500); await p.addScriptTag({ path: process.env.AXE });
    const v = (await p.evaluate(() => axe.run(document, { resultTypes: ['violations'] }))).violations.map(x => `${x.id}: ${x.nodes[0].html.slice(0, 90)}`);
    check(!v.length, `accessibility scan, ${name}${v.length ? ' ' + v.join(' | ') : ''}`); };
  const shot = (p, n) => OUT && (fs.mkdirSync(OUT, { recursive: true }), p.screenshot({ path: path.join(OUT, n + '.png') }));

  // ---- a phone, touch, dark mode on: the game stays in daylight
  let p = await open({ hasTouch: true, isMobile: true, colorScheme: 'dark' });
  check(await p.evaluate(() => getComputedStyle(document.getElementById('card')).colorScheme) === 'light', 'always daytime, even when the phone is in dark mode');
  await scan(p, 'question');
  await roll(p, 'Seoul'); await p.waitForSelector('#sk');
  check(await p.locator('.verdict').count() === 0 && await p.locator('.stops .on').count() === 0 && await p.locator('#pins path').count() === 0, 'the points, the stub and the flag wait while the car rolls');
  check(await p.getAttribute('#card', 'aria-busy') === 'true', 'a screen reader stays quiet while it rolls');
  await shot(p, 'rolling'); await scan(p, 'while it rolls');
  const t0 = Date.now(); await p.waitForSelector('.verdict', { timeout: 15000 });
  check((await p.innerText('.verdict')).includes('Local') && await p.locator('.stops .punch').count() === 1 && await p.locator('#pins .plant').count() === 1, `the result lands with the car (${((Date.now() - t0) / 1000).toFixed(1)}s after the scan)`);
  check(await p.getAttribute('#card', 'aria-busy') === null, 'and a screen reader hears it then');
  await shot(p, 'result'); await scan(p, 'result');
  await p.waitForTimeout(300); await p.click('#ga'); await p.waitForSelector('#g');
  check(await p.locator('.stops .on').count() === 0, 'guess again takes the points back');
  const height = () => p.evaluate(() => +document.getElementById('car').getAttribute('transform').match(/-?[\d.]+/g)[1]);
  await p.waitForTimeout(150); const mid = await height(); await p.waitForTimeout(1500); const top = await height();
  check(mid > top + 20 && top < 240, 'the car climbs back up the hill instead of jumping');
  // ---- skip
  await roll(p, 'Laundromat'); await p.click('#sk'); await p.waitForSelector('.verdict', { timeout: 800 });
  check((await p.innerText('.verdict')).includes('Deep cut'), 'skip the ride shows the result at once');
  await p.evaluate(() => { document.getElementById('nx').click(); }); await next(p);
  // ---- a typo, a very long answer
  await roll(p, 'yuumii coke'); await next(p);
  await roll(p, 'W'.repeat(60)); await p.waitForSelector('#sk');
  check(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'a 60 letter answer does not push the page sideways');
  await next(p);
  await roll(p, '9'); await p.click('#sk'); await next(p);
  await roll(p, 'Skrillexx'); await p.waitForSelector('#yes'); check(true, 'a small typo asks before it rolls'); await scan(p, 'did you mean');
  await p.click('#yes'); await p.click('#sk'); await next(p);
  // ---- the last ride
  check(await p.locator('.counting').count() === 1, 'the score counts up with the last ride');
  await shot(p, 'counting');
  await p.waitForFunction(() => !document.querySelector('.counting'), null, { timeout: 15000 });
  const sc = (await p.getAttribute('.stops', 'aria-label')).match(/\d+/)[0], want = await p.innerText('.ladder .you span'), [n, r] = [await p.innerText('.score'), await p.innerText('.rank')];
  check(n === `${sc} of 20 points` && r === want, `and stops on the right rank (${r}, ${n})`);
  await shot(p, 'rank'); await scan(p, 'rank'); check(!p.errors.length, 'phone: no script errors ' + p.errors.join(' | '));
  await p.context().close();

  // ---- a laptop, keyboard only
  p = await open({ viewport: { width: 1280, height: 800 } });
  check(await p.evaluate(() => document.activeElement === document.body), 'the page does not grab the keyboard on arrival');
  await p.focus('#g');
  for (const [i, g] of ['Seoul', 'Mahjong', 'Coke Zero', '9', 'Skrillex'].entries()) {
    await p.keyboard.type(g); await p.keyboard.press('Enter');
    if (await p.locator('#yes').count()) await p.keyboard.press('Enter');
    await p.waitForSelector('#sk'); await p.keyboard.press('Enter'); await p.waitForSelector('#nx'); await p.keyboard.press('Enter');
    if (i === 0) check(await p.locator('#nx').count() === 1, 'an extra Enter right after skip does not jump past the result');
    await p.waitForTimeout(320); if (await p.locator('#nx').count()) await p.keyboard.press('Enter');
  }
  await p.waitForSelector('.rank'); check(true, 'the whole game works with the keyboard alone'); check(!p.errors.length, 'laptop: no script errors ' + p.errors.join(' | '));
  await p.context().close();

  // ---- 320 px wide with reduced motion
  p = await open({ viewport: { width: 320, height: 568 }, reducedMotion: 'reduce' });
  await roll(p, 'Seoul'); await p.waitForSelector('#nx', { timeout: 500 }); check(await p.locator('#sk').count() === 0, 'reduced motion goes straight to the result');
  for (const g of ['Mahjong', 'Coke Zero', '9', 'Skrillex']) { await p.waitForTimeout(300); await p.click('#nx'); await roll(p, g); if (await p.locator('#yes').count()) await p.click('#yes'); await p.waitForSelector('#nx'); }
  await p.waitForTimeout(300); await p.click('#nx'); await p.waitForSelector('.rank');
  check(await p.locator('.counting').count() === 0 && await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'reduced motion: the rank shows at once, and nothing runs off a 320 px screen');
  check(!p.errors.length, 'reduced motion: no script errors ' + p.errors.join(' | '));
  await b.close(); srv.close(); console.log(bad ? `${bad} failed` : 'all pass'); process.exit(bad ? 1 : 0);
})().catch(async e => { console.error(e.message, '\nThe card said: ' + await now?.innerText('#card').catch(() => '')); process.exit(1); });
