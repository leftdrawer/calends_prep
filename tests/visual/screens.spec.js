import { test, expect } from '@playwright/test';

const SUPABASE_HOST = 'nfrubhmtyqvecckvzmxi.supabase.co';
const FONT_HOSTS = new Set(['fonts.googleapis.com', 'fonts.gstatic.com', 'cdn.jsdelivr.net']);
const FROZEN_NOW = Date.parse('2026-11-16T03:00:00.000Z');
const FAKE_SUPABASE_JS = `window.supabase={createClient(){return {
  auth:{getSession:async()=>({data:{session:sessionStorage.getItem('testRole')?{access_token:'synthetic-family-token'}:null}}),
    getUser:async()=>({data:{user:sessionStorage.getItem('testRole')?{id:'synthetic-user'}:null}}),
    signInWithOAuth:async()=>{sessionStorage.setItem('testRole','owner');return {error:null}},
    signOut:async()=>{sessionStorage.removeItem('testRole');return {error:null}}},
  rpc:async()=>({data:sessionStorage.getItem('testRole')||'guest',error:null})
}}};`;

function stamp(fields) {
  return { by: '은호당', at: '2026-10-01T03:00:00.000Z', ...fields };
}

const RECORDS = {
  'sangbogi:cycle:2026-10': JSON.stringify({
    bought: { baek: stamp({ on: true }) },
    mode: { baek: stamp({ state: 'buy' }) },
    stock: {},
    part: {},
    memo: {},
    shop: {
      baek: stamp({ name: '가족구입처', other: true }),
      g_ssal: stamp({ name: '홍보살', gift: true }),
    },
    list: {
      g_etc: stamp({ items: [{ name: '국화', who: '김보살' }] }),
    },
    done: {},
    hist: [
      { k: 'shop/g_ssal', from: '없음', to: '홍보살', by: '은호당', at: '2026-10-01T03:00:00.000Z' },
    ],
  }),
};
const PUBLIC_RECORDS = {
  'sangbogi:cycle:2026-10': JSON.stringify({
    bought: {}, stock: {}, shop: { g_ssal: { name: '홍보살', gift: true } },
    list: { g_etc: { items: [{ name: '국화', who: '김보살' }] } },
  }),
};

async function installApp(page) {
  const errors = [];
  page.on('pageerror', (error) => errors.push(String(error)));
  await page.addInitScript((now) => {
    class FrozenDate extends Date {
      constructor(...args) {
        if (args.length === 0) super(now);
        else super(...args);
      }
      static now() { return now; }
    }
    window.Date = FrozenDate;
    const originalInterval = window.setInterval;
    window.setInterval = (fn, ms, ...rest) => (ms === 12000 ? 0 : originalInterval(fn, ms, ...rest));
    // 예전 저장값이 라이트 기준 화면을 어둡게 잠그면 비교가 실패한다.
    try { localStorage.setItem('sangbogi:theme', 'dark'); } catch (err) {}
  }, FROZEN_NOW);

  await page.route('**/*', async (route) => {
    const request = route.request();
    const url = new URL(request.url());
    if (url.hostname === '127.0.0.1' || url.hostname === 'localhost' || url.protocol === 'data:' || url.protocol === 'blob:') {
      await route.continue();
      return;
    }
    if (url.hostname === 'cdn.jsdelivr.net' && url.pathname.includes('/@supabase/supabase-js@')) {
      await route.fulfill({ status: 200, contentType: 'application/javascript', body: FAKE_SUPABASE_JS });
      return;
    }
    if (FONT_HOSTS.has(url.hostname)) {
      await route.continue();
      return;
    }
    if (url.hostname !== SUPABASE_HOST || !['/rest/v1/sangbogi', '/rest/v1/sangbogi_guest'].includes(url.pathname)) {
      await route.abort('blockedbyclient');
      return;
    }
    const publicRead = url.pathname.endsWith('sangbogi_guest');
    const records = publicRead ? PUBLIC_RECORDS : RECORDS;
    if (!publicRead && request.headers().authorization === `Bearer ${request.headers().apikey}`) {
      await route.fulfill({ status: 403, contentType: 'application/json', body: '{"message":"private table"}' });
      return;
    }
    if (request.method() === 'GET') {
      const key = url.searchParams.get('key') || '';
      let rows = [];
      if (key.startsWith('eq.')) {
        const id = key.slice(3);
        if (records[id]) rows = [{ value: records[id] }];
      } else if (key.startsWith('like.')) {
        const prefix = key.slice(5).replace(/\*$/, '');
        rows = Object.keys(records).filter((id) => id.startsWith(prefix)).map((id) => ({ key: id }));
      }
      await route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify(rows) });
      return;
    }
    if (request.method() === 'POST') {
      if (publicRead) {
        await route.fulfill({ status: 403, contentType: 'application/json', body: '{"message":"read only"}' });
        return;
      }
      await route.fulfill({ status: 201, contentType: 'application/json', body: '' });
      return;
    }
    await route.abort('blockedbyclient');
  });
  return errors;
}

async function settle(page, fonts = ['Pretendard']) {
  await page.evaluate(async (required) => {
    if (document.fonts) await document.fonts.ready;
    await Promise.all([...document.images].map((img) => (img.complete ? Promise.resolve() : img.decode().catch(() => {}))));
    const families = [...document.fonts].filter((font) => font.status === 'loaded').map((font) => font.family);
    const missing = required.filter((name) => !families.some((family) => family.replace(/["']/g, '').includes(name)));
    if (missing.length) throw new Error('글꼴이 준비되지 않았습니다: ' + missing.join(', ') + ' / 불러온 글꼴: ' + families.join(', '));
  }, fonts);
}

async function freezeMotion(page) {
  await page.addStyleTag({
    content: '.fx-beam-wrap,.fx-light,.fx-orb,.fx-metal-sheen{display:none!important}',
  });
}

async function shoot(page, name, options = {}) {
  await freezeMotion(page);
  await settle(page);
  await expect(page).toHaveScreenshot(name, {
    fullPage: true,
    ...options,
  });
}

test.beforeEach(async ({ page }) => {
  page._visualErrors = await installApp(page);
});

test.afterEach(async ({ page }) => {
  expect(page._visualErrors, page._visualErrors.join('\n')).toEqual([]);
});

test('입구', async ({ page }) => {
  await page.goto('/');
  await expect(page.locator('#othername')).toBeVisible();
  await expect(page.locator('#gate')).toBeVisible();
  await shoot(page, 'gate.png');
});

test('Google 로그인', async ({ page }) => {
  await page.goto('/');
  await page.locator('button[data-name="은호당"]').click();
  await expect(page.locator('#lockpane')).toBeVisible();
  await expect(page.locator('#locktitle')).toHaveText('은호당으로 들어가기');
  await expect(page.locator('#lockverify')).toHaveText(/Google 계정으로 로그인/);
  await shoot(page, 'lock.png');
});

test('초하루 준비', async ({ page }) => {
  await page.goto('/');
  await page.locator('button[data-name="은호당"]').click();
  await page.locator('#lockverify').click();
  await expect(page.locator('#app')).toBeVisible();
  await expect(page.locator('#mename')).toHaveText('은호당');
  await expect(page.locator('#title')).toContainText('초하루');
  await expect(page.locator('#title')).not.toHaveText('불러오는 중');
  await shoot(page, 'family-first-day.png');
});

test('손님 예물', async ({ page }) => {
  await page.goto('/');
  await page.locator('#othername').fill('김보살');
  await page.locator('#otherbtn').click();
  await expect(page.locator('#guestbadge')).toBeVisible();
  await expect(page.locator('#family-prep')).toBeHidden();
  await expect(page.locator('#title')).not.toHaveText('불러오는 중');
  await shoot(page, 'guest.png');
});

test('합동지방', async ({ page }) => {
  await page.goto('/jibang.html');
  await expect(page.locator('#jibang')).toBeVisible();
  await expect(page.locator('#controls')).toBeVisible();
  await page.locator('#jibang').evaluate((img) => img.decode());
  await freezeMotion(page);
  await settle(page, []); // 지방 화면은 웹 글꼴 없이 시스템 한글 글꼴(9차 gemini-frontend-design)
  await expect(page).toHaveScreenshot('jibang.png', {
    fullPage: false,
    animations: 'disabled',
    caret: 'hide',
  });
});
