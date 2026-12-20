#!/usr/bin/env python3
"""Build the bilingual editorial site:
   threads-playbook/index.html      Korean (default)
   threads-playbook/en/index.html   English
   threads-playbook/ko/index.html   redirect -> ../
"""
from pathlib import Path

ROOT = Path('/workspace/threads-playbook')
CSS = (ROOT / 'site_styles.css').read_text(encoding='utf-8')

SITE = 'https://csmin0718.github.io/threads-playbook/'
T19 = 'https://buy.polar.sh/polar_cl_FfuyOazgYN5q8rrRtJBKKUEP0G4LDPUl28eA5331bG5'
T47 = 'https://buy.polar.sh/polar_cl_eklcXoEMQUH1gKuVuMHYboETPuLKMnkAI0Se50WvSF1'
T97 = 'https://buy.polar.sh/polar_cl_jEFlsD4Cch8IAipqDREUxLQKgUUNXP6LKlXqC0xBS0d'
TPRO = 'https://buy.polar.sh/polar_cl_94qrL5skWYoasAPBpHsh6MpaH4aSLd1tAEhYg4LIr9c'
PORTAL = 'https://polar.sh/formd-wire/portal'
FDW = 'https://csmin0718.github.io/formd-wire/'
FDWAPP = 'https://csmin0718.github.io/formd-wire/app.html'
MAIL = 'csmin0718@gmail.com'

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,900;1,700'
         '&family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500'
         '&family=Inter:wght@400;600;700'
         '&family=Noto+Sans+KR:wght@400;500;700'
         '&family=Noto+Serif+KR:wght@600;700;900&display=swap" rel="stylesheet">')

FAVICON = ("<link rel=\"icon\" href=\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' rx='14' fill='%23FAF7F2'/%3E%3Ccircle cx='32' cy='32' r='19' fill='none' stroke='%23241E1C' stroke-width='3'/%3E"
           "%3Ccircle cx='32' cy='32' r='7' fill='none' stroke='%23B57463' stroke-width='3'/%3E%3Ccircle cx='32' cy='32' r='2.5' fill='%239A5D4E'/%3E%3C/svg%3E\">")


def head(lang, base, title, desc, og_image, canonical, extra=''):
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="ko" href="{SITE}">
<link rel="alternate" hreflang="en" href="{SITE}en/">
<link rel="alternate" hreflang="x-default" href="{SITE}">
<meta name="theme-color" content="#FAF7F2">
{extra}
<!-- Open Graph / X -->
<meta property="og:type" content="website">
<meta property="og:site_name" content="The Faceless Threads Playbook">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="The Faceless Threads Playbook — editorial ivory and rose-gold cover card">
<meta property="og:locale" content="{'ko_KR' if lang == 'ko' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if lang == 'ko' else 'ko_KR'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{og_image}">
{FAVICON}
{FONTS}
<style>
{CSS}
</style>
</head>'''


AUTO_REDIRECT = '''<script>
/* Auto language switch for visitors outside Korea (root page only) */
(function () {
  try {
    var p = new URLSearchParams(location.search);
    var saved = null;
    try { saved = localStorage.getItem('tp_lang'); } catch (e) {}
    if (p.get('lang') === 'ko') { try { localStorage.setItem('tp_lang', 'ko'); } catch (e) {} return; }
    if (saved === 'ko') return;
    var nav = (navigator.language || navigator.userLanguage || 'ko').toLowerCase();
    var tz = '';
    try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    var foreign = (nav.indexOf('ko') !== 0 && tz !== 'Asia/Seoul');
    if (saved === 'en' || foreign) {
      var parts = location.search.replace(/^\\?/, '').split('&').filter(function (x) { return x && x.indexOf('lang=') !== 0; });
      var q = parts.length ? ('?' + parts.join('&')) : '';
      document.documentElement.style.visibility = 'hidden';
      location.replace('./en/' + q + location.hash);
    }
  } catch (e) {}
})();
</script>'''


SCRIPT = '''<script>
(function () {
  /* ---- success banner ---- */
  try {
    var p = new URLSearchParams(location.search);
    if (p.get('success') === '1') { document.getElementById('successBar').classList.add('show'); }
  } catch (e) {}

  /* ---- order bump checkbox ---- */
  var chk = document.getElementById('bumpChk');
  if (chk) {
    chk.addEventListener('change', function () {
      var b = document.getElementById('bump');
      if (chk.checked) { b.classList.add('open'); } else { b.classList.remove('open'); }
    });
  }

  /* ---- language toggle: remember manual choice, keep ?master=1 ---- */
  document.querySelectorAll('.seg-toggle a[data-lang]').forEach(function (a) {
    try {
      var q = new URLSearchParams(location.search);
      var keep = [];
      if (q.get('master') === '1') keep.push('master=1');
      if (q.get('success') === '1') keep.push('success=1');
      var base = a.getAttribute('href').split('?')[0].split('#')[0];
      if (keep.length) { a.setAttribute('href', base + '?' + keep.join('&')); }
      a.addEventListener('click', function () {
        try { localStorage.setItem('tp_lang', a.getAttribute('data-lang')); } catch (e) {}
      });
    } catch (e) {}
  });

  /* ---- master auto-approval: ?master=1 / #master / key SCOTT-MASTER-VIP ---- */
  var MASTER_KEY = 'SCOTT-MASTER-VIP';
  function applyMaster() {
    var on = false;
    try { on = localStorage.getItem('tp_master') === '1'; } catch (e) {}
    document.documentElement.classList.toggle('is-master', on);
    return on;
  }
  try {
    var q = new URLSearchParams(location.search);
    if (q.get('master') === '1' || location.hash === '#master') {
      try { localStorage.setItem('tp_master', '1'); } catch (e) {}
    }
    if (q.get('master') === '0') { try { localStorage.removeItem('tp_master'); } catch (e) {} }
  } catch (e) {}
  applyMaster();

  var lo = document.getElementById('masterLogout');
  if (lo) lo.addEventListener('click', function (ev) {
    ev.preventDefault();
    try { localStorage.removeItem('tp_master'); localStorage.setItem('tp_lang', document.documentElement.lang === 'ko' ? 'ko' : 'en'); } catch (e) {}
    location.href = location.pathname;
  });

  var kb = document.getElementById('masterKeyBtn');
  if (kb) kb.addEventListener('click', function (ev) {
    ev.preventDefault();
    var v = (document.getElementById('masterKey').value || '').trim();
    if (v === MASTER_KEY) {
      try { localStorage.setItem('tp_master', '1'); } catch (e) {}
      applyMaster();
      document.getElementById('masterErr').textContent = '';
      var hub = document.getElementById('master');
      if (hub) hub.scrollIntoView({ behavior: 'smooth' });
    } else {
      document.getElementById('masterErr').textContent = document.documentElement.lang === 'ko' ? '키가 일치하지 않습니다.' : 'That key does not match.';
    }
  });

  /* ---- master hub copy buttons ---- */
  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var t = btn.getAttribute('data-copy');
      var done = function () { var o = btn.textContent; btn.textContent = document.documentElement.lang === 'ko' ? '복사됨' : 'Copied'; setTimeout(function () { btn.textContent = o; }, 1400); };
      if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(t).then(done, function () {}); }
    });
  });
})();
</script>'''


# =====================================================================
# KOREAN PAGE
# =====================================================================
def body_ko():
    return f'''
<div class="topline"></div>
<div class="master-bar">🔑 <b>MASTER ACCESS</b> · SCOTT CHOI — 마스터 허브가 페이지 아래에 열려 있습니다 <a id="masterLogout">마스터 종료</a></div>
<div id="successBar" class="success">🎉 결제가 완료되었습니다 — Polar 영수증 메일의 다운로드 링크를 확인해 주세요. 감사합니다.</div>

<header class="site">
  <div class="wrap nav">
    <a class="brand" href="#top"><span class="crest"></span><span><small>ISSUE 02 · VALUE LADDER</small><b>포 페이스 스레드 플레이북</b></span></a>
    <nav class="nav-links">
      <a href="#note">에디터 노트</a>
      <a href="#ladder">가치 사다리</a>
      <a href="#inside">구성</a>
      <a href="#bonuses">보너스</a>
      <a href="#preview">미리보기</a>
      <a href="#vip">VIP</a>
      <a href="#partner">파트너</a>
      <a href="#faq">FAQ</a>
    </nav>
    <div class="nav-right">
      <div class="seg-toggle" role="group" aria-label="언어 선택">
        <a class="on" href="./" data-lang="ko">한국어</a>
        <a href="./en/" data-lang="en">EN</a>
      </div>
      <a class="nav-cta" href="{T47}" target="_blank" rel="noopener">시작하기 — $47</a>
    </div>
  </div>
</header>

<main id="top">

<!-- HERO -->
<section class="hero">
  <div class="watermark" aria-hidden="true">02</div>
  <div class="wrap hero-grid">
    <div>
      <span class="kicker">ISSUE 02 · THE VALUE LADDER EDITION</span>
      <h1><span class="line">스레드로,</span><span class="line"><em>얼굴 없이,</em></span><span class="line">매일 파는 법.</span></h1>
      <p class="standfirst">포 페이스 스레드 플레이북은 <b>짧은 텍스트 포스트</b>로 스레드 계정을 키우고, 댓글을 클릭·DM·디지털 상품 판매로 바꾸는 시스템입니다. 카메라도, 영상 편집도, 큰 팔로워도 필요 없습니다 — 하루 20분이면 됩니다.</p>
      <div class="hero-cta">
        <a class="btn rose" href="{T47}" target="_blank" rel="noopener">플레이북 보기 — $47</a>
        <a class="btn ghost" href="free/10-Hook-Thread-Starter-Kit-KO.pdf" download>무료 스타터 키트 받기</a>
      </div>
      <div class="btn-note"><span>즉시 다운로드</span><span>평생 무료 업데이트</span><span>한국어 · English</span></div>
      <div class="hero-meta"><span><b>6</b>모듈</span><span><b>150</b>훅</span><span><b>50</b>머니 스레드</span><span><b>30</b>AI 프롬프트</span><span><b>5</b>티어</span></div>
    </div>
    <div class="hero-visual">
      <div class="issue-chip"><small>ISSUE</small>02</div>
      <div class="cover"><img src="og-card-ko.png" alt="포 페이스 스레드 플레이북 — 스레드 성장·수익화 플레이북"></div>
      <div class="cover-tag"><b>표지 · ISSUE 02</b>무료 스타터 키트 포함</div>
    </div>
  </div>
</section>

<!-- CONTENTS STRIP -->
<div class="contents">
  <div class="wrap">
    <a href="#note"><span class="cn">01</span><b>에디터 노트</b><span>Why it works</span></a>
    <a href="#ladder"><span class="cn">02</span><b>가치 사다리</b><span>Value ladder</span></a>
    <a href="#inside"><span class="cn">03</span><b>여섯 개의 모듈</b><span>Inside</span></a>
    <a href="#bonuses"><span class="cn">04</span><b>네 가지 보너스</b><span>Bonuses</span></a>
    <a href="#preview"><span class="cn">05</span><b>실제 미리보기</b><span>Look inside</span></a>
    <a href="#vip"><span class="cn">06</span><b>VIP 아틀리에</b><span>The VIP system</span></a>
  </div>
</div>

<!-- 01 EDITOR'S NOTE -->
<section id="note">
  <div class="wrap">
    <div class="chapter">
      <div class="no">01<small>Editor's note</small></div>
      <div>
        <span class="kicker">WHY THIS WORKS</span>
        <h2>조회수는 좋습니다.<br><em>판매</em>가 더 좋습니다.</h2>
      </div>
    </div>
    <div class="two-col">
      <div>
        <p class="dropcap">스레드는 텍스트 우선 플랫폼입니다. 얼굴도, 조명도, 영상 편집도 필요 없습니다. 필요한 건 낯선 사람을 멈추게 하는 <b>훅</b>, 답을 부르는 <b>한 줄</b>, 그리고 “어떻게요?”라고 물었을 때 건네는 <b>명확한 다음 단계</b>뿐입니다.</p>
        <p>대부분의 문제는 노력이 아닙니다. 아침마다 무엇을 쓸지 모르는 것, 글이 터졌을 때 무엇을 해야 할지 모르는 것, 관심을 실제 상품으로 연결하지 못하는 것입니다. 이 플레이북은 템플릿·일일 루틴·프로필 상단의 1/2 + 2/2 퍼널로 세 가지를 한 번에 해결합니다.</p>
        <div class="pullquote">“훅이 사람을 멈추게 하고, 댓글이 도달을 만들고, 1/2 + 2/2 퍼널이 판매를 만듭니다.”</div>
        <p>키트의 모든 예시는 <b>공개·검증 가능한 데이터</b>를 씁니다 — SEC Form D 공시, 13F 보유, 데일리 브리핑. 숫자는 얼굴 없는 계정에 즉각적인 신뢰를 줍니다. 공시 일주일치만으로도 글감은 넘칩니다: 2026년 12월 12–18일 한 주에 <b>1,669건</b>의 공시와 <b>$18.77B</b>의 조달 희망 금액이 접수됐습니다. 같은 워크플로를 내 분야 숫자로 바꿔도 됩니다.</p>
      </div>
      <div>
        <div class="demo-box">
          <div class="cap"><span><b>Our example data</b> · 실제 공개 데이터</span><span>SEC EDGAR</span></div>
          <div class="stat-grid">
            <div class="stat"><b>1,669</b><span>Form D 공시</span></div>
            <div class="stat"><b>$18.77B</b><span>조달 희망 금액</span></div>
            <div class="stat"><b>1,059</b><span>신규 공시</span></div>
            <div class="stat"><b>634</b><span>첫 공시 매니저</span></div>
          </div>
          <div class="src">출처: SEC EDGAR Form D·D/A 공시, 2026년 12월 12–18일. 금액은 자기신고 기준이며 Form D는 프라이빗 청약의 신고일 뿐, 완료나 성과가 아닙니다. 공개 데이터만 사용 — 투자 조언이 아닙니다. <a href="{FDW}" target="_blank" rel="noopener">FormD Wire</a></div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- 02 VALUE LADDER -->
<section id="ladder" class="band">
  <div class="wrap">
    <div class="chapter">
      <div class="no">02<small>Value ladder</small></div>
      <div>
        <span class="kicker">CHOOSE YOUR PATH</span>
        <h2>다섯 개의 칸,<br><em>하나의 길</em>.</h2>
        <p class="lead" style="margin-top:16px">무료 스타터 키트로 시작해서, 필요할 때 다음 칸으로 올라가면 됩니다. 각 칸은 앞 칸이 해결하지 못한 딱 하나의 문제를 풉니다.</p>
      </div>
    </div>

    <div class="ladder">
      <article class="tier">
        <div class="t-no">No. 00</div>
        <span class="badge" style="visibility:hidden">Free</span>
        <h3>10개 훅 스타터 키트</h3>
        <div class="t-sub">Starter Kit</div>
        <p class="t-desc">스레드를 처음 시작하는 분을 위한 무료 맛보기. 이메일 없이 바로 받습니다.</p>
        <ul class="t-list">
          <li>훅 10개 (5가지 스타일)</li>
          <li>1/2 + 2/2 템플릿 1개</li>
          <li>AI 프롬프트 3개</li>
          <li>첫 7일 계획</li>
        </ul>
        <div class="t-price">무료</div>
        <a class="btn ghost" href="free/10-Hook-Thread-Starter-Kit-KO.pdf" download>스타터 키트 PDF 받기</a>
        <div class="t-note">영문판도 <a href="free/10-Hook-Thread-Starter-Kit.pdf" download style="color:var(--rose)">여기</a></div>
      </article>

      <article class="tier">
        <div class="t-no">No. 01</div>
        <span class="badge" style="visibility:hidden">Entry</span>
        <h3>훅 &amp; AI 프롬프트 미니팩</h3>
        <div class="t-sub">Mini-Pack · $19</div>
        <p class="t-desc">매일 아침 “뭘 쓸지” 고민을 끝내는 입문팩. 플레이북과 함께 담기 좋은 추가 상품.</p>
        <ul class="t-list">
          <li>훅 150개 (10개 카테고리)</li>
          <li>AI 프롬프트 30개 (영문)</li>
          <li>스레드 스타터 템플릿 5개</li>
          <li>한국어 보너스: 프롬프트 30개 · 훅 30개</li>
        </ul>
        <div class="t-price">$19<small>약 2.8만 원</small></div>
        <a class="btn ghost" href="{T19}" target="_blank" rel="noopener">미니팩 구매 — $19</a>
        <div class="t-note">즉시 다운로드 · 평생 업데이트</div>
      </article>

      <article class="tier featured">
        <div class="t-no">No. 02</div>
        <span class="badge">가장 많이 선택</span>
        <h3>포 페이스 스레드 플레이북</h3>
        <div class="t-sub">The Playbook · $47</div>
        <p class="t-desc">성장부터 첫 판매까지. 6개 모듈과 4개 보너스, 실전 엑셀 워크북.</p>
        <ul class="t-list">
          <li>6모듈 가이드 PDF + 원문 MD</li>
          <li>보너스 4종: 훅 150 · 머니 스레드 50 · DM 25 · IG 1→5</li>
          <li>5탭 엑셀 워크북 (실제 공시 100건)</li>
          <li>평생 무료 업데이트</li>
        </ul>
        <div class="t-price">$47<small>약 6.9만 원</small></div>
        <a class="btn" href="{T47}" target="_blank" rel="noopener">플레이북 구매 — $47</a>
        <div class="t-note">30일 안에 첫 판매 구조를 만듭니다</div>
      </article>

      <article class="tier">
        <div class="t-no">No. 03</div>
        <span class="badge">베스트 밸류</span>
        <h3>VIP 시스템</h3>
        <div class="t-sub">The VIP System · $97</div>
        <p class="t-desc">플레이북 전체에 자동화·진단·한국어판을 더한 가장 완성도 높은 구성.</p>
        <ul class="t-list">
          <li>플레이북 전체 포함</li>
          <li>AI 자동화 프롬프트 마스터팩 (워크플로 12개 · 영·한)</li>
          <li>90일 콘텐츠 캘린더 (엑셀)</li>
          <li>프로필·퍼널 50문항 셀프 진단</li>
          <li>한국어판: 요약 · 훅 100 · 머니 스레드 30 · 프롬프트</li>
          <li>FormD Wire Pro 1개월 이용 가이드</li>
        </ul>
        <div class="t-price">$97<small>약 14.2만 원</small></div>
        <a class="btn ghost" href="{T97}" target="_blank" rel="noopener">VIP 구매 — $97</a>
        <div class="t-note">한국어판 · English edition 포함</div>
      </article>

      <article class="tier">
        <div class="t-no">No. 04</div>
        <span class="badge" style="visibility:hidden">Recurring</span>
        <h3>FormD Wire Pro</h3>
        <div class="t-sub">Recurring · $79/mo</div>
        <p class="t-desc">매일 글감을 공급하는 SEC Form D 데이터 피드. 언제든 해지.</p>
        <ul class="t-list">
          <li>SEC Form D·D/A 구조화 피드</li>
          <li>CSV · JSON 내보내기</li>
          <li>주간 브리핑</li>
          <li>Pro 라이선스 키 (FDWPRO)</li>
        </ul>
        <div class="t-price">$79<small>/월 · 약 11.6만 원</small></div>
        <a class="btn ghost" href="{TPRO}" target="_blank" rel="noopener">구독하기 — $79/월</a>
        <div class="t-note">공개 공시 사실 데이터 · 투자 조언 아님</div>
      </article>
    </div>

    <!-- comparison table -->
    <div class="ladder-table">
      <table class="cmp">
        <thead>
          <tr>
            <th>티어 비교</th>
            <th>스타터<small>무료</small></th>
            <th>미니팩<small>$19</small></th>
            <th>플레이북<small>$47</small></th>
            <th>VIP<small>$97</small></th>
            <th>Pro<small>$79/월</small></th>
          </tr>
        </thead>
        <tbody>
          <tr><td>한 줄 정의</td><td>맛보기</td><td>입문팩</td><td>코어 시스템</td><td>올인원</td><td>월 데이터 피드</td></tr>
          <tr><td>스레드 훅</td><td>10</td><td>150</td><td>150</td><td>150 + 한국어 100</td><td class="n">—</td></tr>
          <tr><td>AI 프롬프트</td><td>3</td><td>30 (영·한)</td><td>10 (모듈 06)</td><td>30 + 자동화 워크플로 12</td><td class="n">—</td></tr>
          <tr><td>6모듈 가이드 PDF</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td><td class="y">✓</td><td class="n">—</td></tr>
          <tr><td>머니 스레드 50</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td><td class="y">✓ <span style="font-size:11px;color:var(--muted)">+한국어 30</span></td><td class="n">—</td></tr>
          <tr><td>DM 스크립트 25</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td><td class="y">✓</td><td class="n">—</td></tr>
          <tr><td>엑셀 워크북</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td><td class="y">✓ <span style="font-size:11px;color:var(--muted)">+90일 캘린더</span></td><td class="n">—</td></tr>
          <tr><td>한국어판</td><td class="y">✓</td><td class="y">✓</td><td class="n">— <span style="font-size:11px;color:var(--muted)">(영문)</span></td><td class="y">✓</td><td class="n">—</td></tr>
          <tr><td>셀프 진단 50문항</td><td class="n">—</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td><td class="n">—</td></tr>
          <tr><td>FormD Wire Pro 1개월</td><td class="n">—</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td><td class="y">✓ <span style="font-size:11px;color:var(--muted)">(구독)</span></td></tr>
          <tr><td>평생 업데이트</td><td class="y">✓</td><td class="y">✓</td><td class="y">✓</td><td class="y">✓</td><td>구독 기간</td></tr>
          <tr><td>가격</td><td class="p">무료</td><td class="p">$19</td><td class="p">$47</td><td class="p">$97</td><td class="p">$79/월</td></tr>
        </tbody>
      </table>
    </div>

    <!-- ORDER BUMP -->
    <div class="bump" id="bump">
      <input type="checkbox" id="bumpChk" aria-label="미니팩 함께 담기">
      <div>
        <div class="b-title">주문 범프 — 플레이북과 함께 담기</div>
        <div class="b-desc">「훅 &amp; AI 프롬프트 미니팩」(+$19)을 함께 담으면 훅 150개·AI 프롬프트 30개·템플릿 5개·한국어 보너스를 바로 받습니다. 본 상품을 산 뒤 가장 먼저 쓰게 되는 추가 상품입니다.</div>
      </div>
      <div class="b-price">+$19</div>
      <div class="bump-extra">
        <p>Polar에서는 상품별로 결제가 나뉩니다. 아래 버튼으로 미니팩을 추가 결제하면 같은 이메일의 Polar 고객 포털에 두 상품이 함께 모입니다.</p>
        <a class="btn rose small" href="{T19}" target="_blank" rel="noopener">미니팩 추가 결제 — $19</a>
      </div>
    </div>
  </div>
</section>

<!-- 03 INSIDE -->
<section id="inside">
  <div class="wrap">
    <div class="chapter">
      <div class="no">03<small>Inside</small></div>
      <div>
        <span class="kicker">SIX MODULES, STEP BY STEP</span>
        <h2>여섯 개의 모듈,<br><em>하나의 워크플로</em>.</h2>
        <p class="lead" style="margin-top:16px">첫 글부터 첫 판매까지 — 매일 돌릴 수 있는 순서로 정리했습니다.</p>
      </div>
    </div>
    <div class="modules">
      <article class="module"><div class="m-no">01</div><h3>파는 프로필 만들기</h3><p>이름·소개·토픽 태그·링크 하나, 그리고 방문자를 클릭으로 바꾸는 고정 1/2 + 2/2 퍼널.</p></article>
      <article class="module"><div class="m-no">02</div><h3>반복되는 바이럴 텍스트</h3><p>5가지 글 유형, 텍스트 훅의 해부, 훅 공식 15개, 계정을 지키는 게시 규칙.</p></article>
      <article class="module"><div class="m-no">03</div><h3>댓글 엔진</h3><p>0에서 시작하는 방법 — 댓글 20개 규칙, 댓글→프로필 흐름, 글이 터졌을 때 할 일.</p></article>
      <article class="module"><div class="m-no">04</div><h3>스토리 셀링 &amp; 셀 스레드</h3><p>5단계 스토리 프레임, 공개 데이터 증거 글, 1/2 + 2/2 셀 스레드, 부담 없는 소프트 CTA.</p></article>
      <article class="module"><div class="m-no">05</div><h3>마감하는 DM</h3><p>따뜻한 댓글을 구매자로 바꾸는 4단계 DM 흐름, 가격·스토어 체크리스트, 링크인바이오 퍼널.</p></article>
      <article class="module"><div class="m-no">06</div><h3>첫 30일</h3><p>주차별 계획, 8단계 공개 데이터 워크플로, AI 프롬프트 10개, 30일 콘텐츠 캘린더.</p></article>
    </div>
  </div>
</section>

<!-- 04 BONUSES -->
<section id="bonuses" class="band">
  <div class="wrap">
    <div class="chapter">
      <div class="no">04<small>The vitrine</small></div>
      <div>
        <span class="kicker">FOUR BONUSES INCLUDED</span>
        <h2>네 가지 보너스,<br><em>$158 상당</em>.</h2>
        <p class="lead" style="margin-top:16px">“뭘 쓸지 모르겠다”, “뭘 팔지 모르겠다”, “뭐라고 답할지 모르겠다”, “인스타까지 할 시간이 없다” — 각각의 변명을 하나씩 없애 줍니다.</p>
      </div>
    </div>
    <div class="bonuses">
      <article class="bonus">
        <div class="bonus-top"><span class="bonus-tag">Bonus #1</span><span class="value">VALUE $37</span></div>
        <h3>더 훅 뱅크 — 150개</h3>
        <p>10개 카테고리 × 15개 = 150개 훅 — 숫자 충격, 역발상, 호기심 격차, 스토리, 목록, 전/후, 질문, 시의성, 사례, 소프트 세일. 하나를 골라 실제 숫자만 채우면 됩니다. 좋은 글 대부분은 훅 한 줄 + 문장 하나입니다.</p>
      </article>
      <article class="bonus">
        <div class="bonus-top"><span class="bonus-tag">Bonus #2</span><span class="value">VALUE $47</span></div>
        <h3>50개 머니 스레드</h3>
        <p>조회수를 판매로 바꾸는 빈칸 채우기 1/2 + 2/2 글 50개 — 증거형 15, 스토리 10, 셀 스레드 10, 소프트 CTA 10, 기타 5. 좋아요가 아니라 판매를 만드는 글들입니다.</p>
      </article>
      <article class="bonus">
        <div class="bonus-top"><span class="bonus-tag">Bonus #3</span><span class="value">VALUE $37</span></div>
        <h3>더 DM 클로저 — 25개</h3>
        <p>“어떻게요?”에 대한 첫 응답, 확인 질문, 흔한 반론 5가지 답변, 후속 메시지, 구매 후 안내까지 — 부담 없이 파는 댓글·DM 스크립트 25개.</p>
      </article>
      <article class="bonus">
        <div class="bonus-top"><span class="bonus-tag">Bonus #4</span><span class="value">VALUE $37</span></div>
        <h3>스레드 → 인스타 1→5 시스템</h3>
        <p>잘된 스레드 하나를 약 20분 만에 인스타 5종 콘텐츠로 — 표지 카드, 캐러셀, 명언 그래픽, 스토리, 캡션. 실제 Form D 공시 100건이 들어간 5탭 엑셀 워크북도 함께.</p>
      </article>
    </div>
  </div>
</section>

<!-- 05 PREVIEW -->
<section id="preview">
  <div class="wrap">
    <div class="chapter">
      <div class="no">05<small>Look inside</small></div>
      <div>
        <span class="kicker">REAL PREVIEWS · NO FAKE SCREENSHOTS</span>
        <h2>사기 전에,<br><em>안을 들여다보세요</em>.</h2>
        <p class="lead" style="margin-top:16px">지어낸 매출 스크린샷도, 만들어 낸 후기도 없습니다. 번들의 실제 페이지와, 워크플로가 쓰는 실제 공개 데이터입니다.</p>
      </div>
    </div>

    <div class="previews">
      <div>
        <div class="preview-card">
          <div class="cap"><span><b>실제 데이터 카드 예시</b> · 1080×1080</span><span>card-formd-week.png</span></div>
          <div class="inner"><img class="preview-img" src="card-formd-week.png" alt="1080x1080 데이터 카드 예시: Form D 공시 1,669건, $18.77B" loading="lazy"></div>
        </div>

        <div class="preview-card" style="margin-top:18px">
          <div class="cap"><span><b>실제 Form D 피드 발췌</b> · 워크북 “FormD Feed (100 real)” 탭</span><span>SEC EDGAR</span></div>
          <div class="inner">
            <div class="table-wrap">
              <table class="data">
                <thead><tr><th>회사 / 펀드</th><th>공시일</th><th>전략</th><th style="text-align:right">조달 희망</th></tr></thead>
                <tbody>
                  <tr><td>Menlo Inflection V, L.P.</td><td>2026-12-14</td><td>Venture capital</td><td class="num">$2,000,000,000</td></tr>
                  <tr><td>Pearlmark Realty Senior Mortgage Partners I-C, L.L.C.</td><td>2026-12-17</td><td>Real estate</td><td class="num">$1,500,000,000</td></tr>
                  <tr><td>Asana Partners Fund IV, LP</td><td>2026-12-17</td><td>Private equity</td><td class="num">$1,500,000,000</td></tr>
                </tbody>
              </table>
            </div>
            <div class="src" style="padding-top:12px;color:var(--faint);font-size:12px;line-height:1.6">2026년 12월 12–18일 공시 중 실제 행. 금액은 공시된 그대로(자기신고). 워크북의 모든 행은 공식 SEC EDGAR 원문으로 연결됩니다. 투자 조언이 아닙니다.</div>
          </div>
        </div>
      </div>

      <div>
        <div class="preview-card">
          <div class="cap"><span><b>다운로드에 들어 있는 것</b></span><span>ZIP · 즉시</span></div>
          <div class="inner kit-list">
            <div class="kit-item"><div class="ic">PDF</div><div><b>01 · 플레이북 가이드</b><span>6개 모듈 · PDF + Markdown 원문</span></div></div>
            <div class="kit-item"><div class="ic">150</div><div><b>Bonus #1 · 훅 뱅크</b><span>10개 카테고리 150개 훅 (.md)</span></div></div>
            <div class="kit-item"><div class="ic">50</div><div><b>Bonus #2 · 50 머니 스레드</b><span>증거 · 스토리 · 셀 · 소프트 CTA (.md)</span></div></div>
            <div class="kit-item"><div class="ic">25</div><div><b>Bonus #3 · DM 클로저</b><span>오프너 · 질문 · 반론 · 후속 · 구매 후 (.md)</span></div></div>
            <div class="kit-item"><div class="ic">1→5</div><div><b>Bonus #4 · 스레드 → 인스타</b><span>표지 · 캐러셀 · 명언 · 스토리 · 캡션 (.md)</span></div></div>
            <div class="kit-item"><div class="ic">XLS</div><div><b>Sample-FormD-Workflow.xlsx</b><span>5탭 · 실제 공시 100건 · 7일 플랜 · 훅 150 · 주간 트래커</span></div></div>
          </div>
        </div>

        <div class="preview-card" style="margin-top:18px">
          <div class="cap"><span><b>샘플 훅</b> · Bonus #1에서</span><span>1 / 150</span></div>
          <div class="inner">
            <div class="hook-sample"><small>01 · 숫자 충격</small>$[X]가 공시 한 줄에 찍혀 있었습니다. 아무도 안 봤습니다.</div>
            <div class="hook-sample"><small>02 · 역발상</small>다들 [헤드라인]만 봅니다. 공시는 돈이 다른 곳으로 갔다고 말합니다.</div>
            <div class="hook-sample"><small>03 · 호기심 격차</small>[업종] 회사가 처음 보는 공시를 냈습니다.</div>
            <div class="hook-sample"><small>04 · 소프트 세일</small>매일 아침 쓰는 방식을 플레이북 하나에 정리했습니다. 프로필 고정글에 링크.</div>
          </div>
        </div>

        <div class="preview-card" style="margin-top:18px">
          <div class="cap"><span><b>1/2 + 2/2 퍼널</b> · 모듈 01</span><span>Anatomy</span></div>
          <div class="inner funnel-demo">
            <div class="funnel-post"><div class="tag">1/2 · 본문</div><p>프라이빗 펀드 하나가 $2,000,000,000을 원한다고 공시했습니다.<br><br>지금까지 모인 돈은 0원. 사상 첫 Form D.<br><br>이 공시가 말해 주는 것: 1/2</p></div>
            <div class="funnel-post"><div class="tag">2/2 · 바로 아래 답글</div><p>궁금해하시는 분들을 위해 👇<br><a class="funnel-link" href="{SITE}" target="_blank" rel="noopener">csmin0718.github.io/threads-playbook/</a><br><br>2/2</p></div>
          </div>
          <div class="src" style="padding:0 20px 18px;color:var(--faint);font-size:12px">링크 미리보기는 이 페이지의 Open Graph 이미지로 그려집니다 — 페이지 맨 위의 아이보리·로즈골드 카드. 1/2 글은 프로필에 고정하세요.</div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- 06 VIP -->
<section id="vip" class="band-sand">
  <div class="wrap">
    <div class="chapter">
      <div class="no">06<small>The VIP atelier</small></div>
      <div>
        <span class="kicker">THE VIP SYSTEM · $97</span>
        <h2>모든 것을 한 상자에,<br><em>VIP 시스템</em>.</h2>
        <p class="lead" style="margin-top:16px">$97 VIP 시스템은 $47 플레이북 전체에 자동화·진단·한국어판을 더한, 가장 완성도 높은 구성입니다.</p>
      </div>
    </div>
    <div class="atelier">
      <div class="atelier-item"><div class="ai-no">01</div><div><h3>AI 자동화 프롬프트 마스터팩</h3><p>12개 자동화 워크플로(프롬프트 체인) — 매일 15분 콘텐츠 파이프라인, 공개 데이터 → 글 10개, 30개 글 몰아 쓰기, 댓글·DM 분류, 1스레드 → 인스타 5종, 주간 리뷰, 팩트체크까지. 영문 + 한국어.</p></div></div>
      <div class="atelier-item"><div class="ai-no">02</div><div><h3>90일 콘텐츠 캘린더 (Excel)</h3><p>90일치 주제·글 유형·훅 각도, 하루 3블록 리듬, 12주 지표 트래커, 홍보 자산 링크 모음 — 한 파일에서 3개월을 운영합니다.</p></div></div>
      <div class="atelier-item"><div class="ai-no">03</div><div><h3>프로필·퍼널 50문항 셀프 진단</h3><p>프로필·고정 퍼널·글 품질·댓글 엔진·상품/결제 5개 영역, 100점 채점표. 점수별 처방과 이번 주에 고칠 한 가지를 알려 줍니다.</p></div></div>
      <div class="atelier-item"><div class="ai-no">04</div><div><h3>한국어판 (KO)</h3><p>가이드 핵심 요약, 한국어 스레드 훅 100개, 머니 스레드 템플릿 30개, 자동화 프롬프트, 셀프 진단 체크리스트.</p></div></div>
      <div class="atelier-item"><div class="ai-no">05</div><div><h3>FormD Wire Pro 1개월 이용 가이드</h3><p>주문 영수증 회신으로 신청하는 1개월 Pro 이용 안내와, 매일 공개 공시 데이터를 글로 바꾸는 5단계 워크플로, 글감 10가지.</p></div></div>
      <div class="atelier-item"><div class="ai-no">06</div><div><h3>플레이북 전체 포함</h3><p>6모듈 가이드 PDF + 보너스 4종(훅 150 · 머니 스레드 50 · DM 25 · IG 1→5) + 5탭 엑셀 워크북.</p></div></div>
    </div>
    <div class="atelier-cta">
      <a class="btn rose" href="{T97}" target="_blank" rel="noopener">VIP 시스템 구매 — $97</a>
      <a class="btn ghost" href="free/10-Hook-Thread-Starter-Kit-KO.pdf" download>무료 스타터 키트 먼저 받기</a>
    </div>
    <div class="btn-note" style="justify-content:center"><span>즉시 다운로드</span><span>한국어판 · English edition</span><span>평생 무료 업데이트</span></div>
  </div>
</section>

<!-- 07 RECURRING -->
<section id="pro" class="band">
  <div class="wrap">
    <div class="chapter">
      <div class="no">07<small>Recurring</small></div>
      <div>
        <span class="kicker">FORMD WIRE PRO · $79/MONTH</span>
        <h2>매일 반복되는 글감,<br><em>매달 반복되는 데이터</em>.</h2>
      </div>
    </div>
    <div class="two-col">
      <div>
        <p>FormD Wire Pro는 SEC EDGAR의 <b>Form D·D/A 공시</b>를 매일 구조화해 CSV·JSON으로 공급하고, 주간 브리핑과 Pro 라이선스 키(FDWPRO)를 제공하는 데이터 피드입니다. 매일 아침 “오늘은 뭘 쓰지?”의 답을 공시에서 꺼내 쓰는 도구입니다.</p>
        <ul class="checklist">
          <li>매일 갱신되는 Form D·D/A 구조화 피드와 CSV·JSON 내보내기</li>
          <li>주간 공시 브리핑과 무료 샘플(최신 100건, 5탭 엑셀)</li>
          <li>Pro 라이선스 키로 app 페이지 Pro 뷰 자동 해금</li>
          <li>언제든 해지 — 월 $79, 연 $790</li>
        </ul>
        <p style="font-size:12.5px;color:var(--faint);margin-top:16px">공개 공시 사실 데이터만 제공합니다. 투자 추천·매매 시그널·종목 평가가 아니며 투자 조언이 아닙니다.</p>
      </div>
      <div class="demo-box" style="padding:30px">
        <div class="cap"><span><b>FormD Wire Pro</b> · 월 구독</span><span>Polar</span></div>
        <div class="stat-grid" style="margin-top:0">
          <div class="stat"><b>매일</b><span>Form D·D/A 피드</span></div>
          <div class="stat"><b>$79</b><span>월 · 약 11.6만 원</span></div>
          <div class="stat"><b>CSV·JSON</b><span>구조화 내보내기</span></div>
          <div class="stat"><b>언제든</b><span>해지</span></div>
        </div>
        <div style="text-align:center;margin-top:22px">
          <a class="btn rose" href="{TPRO}" target="_blank" rel="noopener">FormD Wire Pro 구독 — $79/월</a>
          <div class="btn-note" style="justify-content:center"><span>월 구독</span><span>Pro 라이선스 키 발급</span></div>
        </div>
        <div class="src">사이트: <a href="{FDW}" target="_blank" rel="noopener">csmin0718.github.io/formd-wire</a> · 무료 샘플 먼저 보기</div>
      </div>
    </div>
  </div>
</section>

<!-- 08 WHO -->
<section id="who">
  <div class="wrap">
    <div class="chapter">
      <div class="no">08<small>Who it's for</small></div>
      <div>
        <span class="kicker">IS THIS FOR YOU?</span>
        <h2>이런 분께<br><em>맞습니다</em>.</h2>
      </div>
    </div>
    <div class="who">
      <div class="who-col yes">
        <h3 style="color:var(--rose)">이런 분께 맞습니다</h3>
        <ul>
          <li>카메라 앞에 나오지 않고, 영상 없이 <b>스레드</b>를 키우고 싶은 분</li>
          <li>디지털 상품·서비스·제휴 오퍼를 팔고 있거나, 팔 준비가 된 분</li>
          <li>글은 쓰는데 조회·클릭·판매가 제자리인 분</li>
          <li>퇴근 후·육아 사이 <b>하루 20분</b>으로 돌아가는 루틴을 원하는 분</li>
          <li>스레드를 처음 시작하는 분 — 처음부터 제대로 시작하고 싶은 분</li>
        </ul>
      </div>
      <div class="who-col skip">
        <h3>이런 분께는 안 맞습니다</h3>
        <ul>
          <li>하루 아침에 결과를 원하는 분</li>
          <li>30일을 버텨 보지 않고 포기하는 분</li>
          <li>“대박 보장”을 찾는 분 — 이건 워크플로 툴킷이지 보장이 아닙니다</li>
          <li>투자 종목 추천·매매 시그널을 찾는 분 (이 키트는 그게 아닙니다)</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<!-- 09 PRICING -->
<section id="pricing" class="band-sand">
  <div class="wrap center">
    <div class="chapter" style="text-align:left">
      <div class="no">09<small>The editor's pick</small></div>
      <div>
        <span class="kicker">EVERYTHING YOU GET TODAY</span>
        <h2>오늘, 플레이북 한 권으로<br><em>시작하세요</em>.</h2>
      </div>
    </div>
    <div class="price-card">
      <div class="top"><span>Editor's pick · 오늘의 구성</span><span>$47 ONE-TIME</span></div>
      <div class="price-row"><span>The Faceless Threads Playbook (6모듈 전체 가이드)</span><span>$47</span></div>
      <div class="price-row"><span>Bonus #1 — 더 훅 뱅크 (150개 훅, 10개 카테고리)</span><span>$37</span></div>
      <div class="price-row"><span>Bonus #2 — 50 머니 스레드</span><span>$47</span></div>
      <div class="price-row"><span>Bonus #3 — 더 DM 클로저 (25개 스크립트)</span><span>$37</span></div>
      <div class="price-row"><span>Bonus #4 — 스레드 → 인스타 1→5 시스템 + 엑셀 워크북</span><span>$37</span></div>
      <div class="price-total">
        <div><span class="old">$205</span><b style="font-size:13px;color:var(--muted);letter-spacing:.06em">TOTAL VALUE</b></div>
        <div class="now">$47</div>
      </div>
      <div class="price-cta">
        <a class="btn block" href="{T47}" target="_blank" rel="noopener">플레이북 구매 — $47</a>
        <div class="btn-note" style="justify-content:center"><span>Polar 안전 결제</span><span>즉시 다운로드</span><span>일회성 결제</span></div>
        <div class="guarantee">결제 직후 ZIP 번들 전체를 받습니다: PDF 가이드, 보너스 4종, 엑셀 워크북. 평생 무료 업데이트 — 플레이북과 보너스의 새 판은 언제나 무료입니다. 결제 전 <a href="#bump" style="color:var(--rose)">미니팩(+$19)</a>을 함께 담을 수도 있습니다.</div>
      </div>
    </div>
    <div class="btn-note" style="justify-content:center;margin-top:22px"><span>더 완성도 높은 구성을 원하면 <a href="{T97}" target="_blank" rel="noopener" style="color:var(--rose);font-weight:700">VIP 시스템 — $97</a></span></div>
  </div>
</section>

<!-- 10 PARTNER -->
<section id="partner" class="band">
  <div class="wrap">
    <div class="chapter">
      <div class="no">10<small>The circle</small></div>
      <div>
        <span class="kicker">CREATOR PARTNER PROGRAM</span>
        <h2>함께 파는 크리에이터,<br><em>The Circle</em>.</h2>
        <p class="lead" style="margin-top:16px">이미 스레드·인스타·뉴스레터·커뮤니티를 운영하고 있다면, 개인 추천 코드로 수익을 나눌 수 있습니다.</p>
      </div>
    </div>
    <div class="partner-box">
      <div>
        <div class="commission">30%</div>
        <div class="commission-label">Every referred sale · 추천 판매당</div>
        <p style="margin-top:22px;color:var(--muted);font-size:14.5px">플레이북($47)과 VIP 시스템($97) 추천 판매에 대해 30% 수수료. 미니팩($19)은 30%. 추천은 <b>개인 코드 기준 30일 귀속</b>, 매월 말 정산(PayPal 또는 국내 계좌).</p>
        <div class="btn-note" style="color:var(--muted)"><span>개인 추천 코드</span><span>홍보 카드·문구 패키지 제공</span><span>월 1회 정산</span></div>
        <a class="btn rose" style="margin-top:20px" href="mailto:{MAIL}?subject=PARTNER%20%E2%80%94%20The%20Circle&body=%EC%95%88%EB%85%95%ED%95%98%EC%84%B8%EC%9A%94%2C%20The%20Circle%20%ED%8C%8C%ED%8A%B8%EB%84%88%20%EC%8B%A0%EC%B2%AD%ED%95%A9%EB%8B%88%EB%8B%A4.%0A%0A-%20%EC%9A%B4%EC%98%81%20%EC%B1%84%EB%84%90%2F%ED%8C%94%EB%A1%9C%EC%9B%8C%20%EC%88%98%3A%20%0A-%20%EC%A3%BC%EC%A0%9C%3A%20%0A-%20%ED%9D%AC%EB%A7%9D%20%EC%BD%94%EB%93%9C%3A%20">파트너 신청 — 이메일 보내기</a>
      </div>
      <ol class="partner-steps">
        <li><span class="ps-no">01</span><div><b>신청</b>운영 채널과 주제를 적어 <a href="mailto:{MAIL}?subject=PARTNER" style="color:var(--rose)">{MAIL}</a>로 “PARTNER” 메일을 보냅니다.</div></li>
        <li><span class="ps-no">02</span><div><b>코드 발급</b>1영업일 안에 개인 추천 코드와 홍보 카드·문구 패키지(한/영)를 보내 드립니다.</div></li>
        <li><span class="ps-no">03</span><div><b>공유 &amp; 정산</b>추천 코드가 붙은 링크로 공유하면, 팔린 만큼 매월 말 정산합니다.</div></li>
      </ol>
    </div>
    <p style="max-width:820px;margin:22px auto 0;font-size:12.5px;color:var(--muted);text-align:center;line-height:1.7">표시 의무: 제휴·추천 글에는 본문 첫 부분에 “제휴(광고) 링크 포함” 등 경제적 이해관계를 표시해야 합니다(공정위 추천·보증 심사지침). 수익 보장·투자 추천·“무조건” 표현은 사용하지 않으며, 그런 문구로 홍보된 판매는 정산하지 않습니다.</p>
  </div>
</section>

<!-- 11 FAQ -->
<section id="faq">
  <div class="wrap">
    <div class="chapter" style="justify-items:center; grid-template-columns:1fr; text-align:center">
      <div>
        <span class="kicker" style="justify-content:center">QUESTIONS</span>
        <h2>자주 묻는 질문</h2>
        <div class="orn" aria-hidden="true"><i></i></div>
      </div>
    </div>
    <div class="faq">
      <details open>
        <summary>어디서부터 시작해야 하나요?</summary>
        <div class="a">무료 스타터 키트로 시작하세요. 훅 10개·템플릿 1개·프롬프트 3개로 첫 글을 올려 보고, 더 필요하면 미니팩($19) → 플레이북($47) → VIP($97) 순서로 올라가면 됩니다. 각 칸은 앞 칸이 해결하지 못한 하나의 문제를 풉니다.</div>
      </details>
      <details>
        <summary>한국어로 된 안내가 있나요?</summary>
        <div class="a">네. 이 페이지와 무료 스타터 키트는 전부 한국어이고, 미니팩에는 한국어 프롬프트 30개·훅 30개 보너스가, VIP 시스템에는 한국어판(가이드 핵심 요약·훅 100개·머니 스레드 템플릿 30개·자동화 프롬프트·셀프 진단)이 들어 있습니다. 플레이북 본편은 영어로 제공됩니다.</div>
      </details>
      <details>
        <summary>결제는 어떤 통화로 하나요? 원화로도 볼 수 있나요?</summary>
        <div class="a">결제는 Polar에서 달러(USD)로 진행되며, 카드사 환율에 따라 원화로 청구됩니다. 페이지의 원화 금액은 환율에 따른 참고 금액(약 2.8만/6.9만/14.2만/11.6만 원)입니다. 세금·수수료는 결제 화면에서 확인할 수 있습니다.</div>
      </details>
      <details>
        <summary>무료 스타터 키트는 어떻게 받나요?</summary>
        <div class="a">페이지의 <b>무료 스타터 키트 받기</b> 버튼을 누르면 PDF가 바로 다운로드됩니다. 이메일 주소를 입력하지 않아도 됩니다. 영문판은 <a href="free/10-Hook-Thread-Starter-Kit.pdf" download>여기</a>에서 받을 수 있습니다.</div>
      </details>
      <details>
        <summary>파일은 어떤 형식이고, 어떻게 받나요?</summary>
        <div class="a">모든 상품은 ZIP 번들(PDF·Markdown·Excel)로 제공됩니다. 결제 직후 Polar 화면에서 바로 다운로드할 수 있고, 같은 링크가 Polar 영수증 메일과 고객 포털에도 남습니다.</div>
      </details>
      <details>
        <summary>환불이나 문의는 어떻게 하나요?</summary>
        <div class="a">Polar 영수증 메일에 답장하시거나 <a href="mailto:{MAIL}">csmin0718@gmail.com</a>으로 연락해 주세요. 다운로드 문제, 환불 문의를 도와드립니다. 스레드는 변화가 빠르기 때문에 플레이북과 보너스의 업데이트 판은 무료로 포함됩니다.</div>
      </details>
      <details>
        <summary>VIP의 FormD Wire Pro 1개월은 어떻게 쓰나요?</summary>
        <div class="a">VIP 구매 영수증 메일에 “VIP FormD Pro”라고 답장하시면(주문번호 포함) 영업일 2일 안에 Pro 라이선스 키(FDWPRO)를 보내 드립니다. <a href="{FDWAPP}" target="_blank" rel="noopener">app.html?license=1</a>에 키를 넣으면 Pro 뷰가 열립니다. 카드 등록이나 자동 갱신은 없습니다.</div>
      </details>
      <details>
        <summary>스레드 계정이 없어도 되나요? 대신 만들어 주나요?</summary>
        <div class="a">계정은 직접 만드셔야 합니다. 이 키트는 계정 생성·대행 로그인·자동 게시를 제공하지 않으며, 내 계정으로 직접 운영하는 방법(글쓰기·댓글·DM·퍼널)을 가르치는 워크플로 툴킷입니다.</div>
      </details>
      <details>
        <summary>제휴·파트너로 함께 팔 수 있나요?</summary>
        <div class="a">네. <b>The Circle</b> 파트너 프로그램은 추천 판매에 30% 수수료를 드립니다. 운영 채널을 적어 <a href="mailto:{MAIL}?subject=PARTNER">csmin0718@gmail.com</a>으로 “PARTNER”라고 보내 주세요. 제휴 글에는 경제적 이해관계 표시가 필요합니다.</div>
      </details>
      <details>
        <summary>투자 조언이나 종목 추천인가요?</summary>
        <div class="a">아닙니다. 이 키트는 교육·워크플로 툴킷이며, 공개 공시 데이터를 글감으로 바꾸는 방법을 다룹니다. 투자 추천·매매 시그널·수익 보장은 제공하지 않습니다. 게시하는 모든 숫자는 원문 공개 자료에서 직접 확인하세요.</div>
      </details>
    </div>
    <div class="disclaimer">성과는 본인의 노력과 꾸준함에 따라 달라집니다. 교육·워크플로 툴킷이며 투자 조언이 아닙니다. Meta, Threads, Instagram, SEC와 제휴 관계가 없습니다. 데이터 참고치는 2026년 12월 12–18일 SEC EDGAR Form D 공시 기준이며 금액은 자기신고입니다.</div>
  </div>
</section>

{master_hub_ko()}
</main>

<footer>
  <div class="wrap foot">
    <div>
      <b class="fbrand">포 페이스 스레드 플레이북</b>
      <p style="margin-top:10px;max-width:360px">얼굴 없이, 짧은 글로 스레드를 키우고 매일 파는 구조. Issue 02 · Value Ladder Edition.</p>
    </div>
    <div>
      <ul>
        <li><a href="#ladder">가치 사다리</a></li>
        <li><a href="#vip">VIP 시스템</a></li>
        <li><a href="#partner">파트너 (The Circle)</a></li>
        <li><a href="{FDW}" target="_blank" rel="noopener">FormD Wire 공개 데이터</a></li>
      </ul>
    </div>
    <div>
      <ul>
        <li><a href="https://www.threads.com/@stocks_economy" target="_blank" rel="noopener">Threads @stocks_economy</a></li>
        <li><a href="https://www.instagram.com/stocks_economy/" target="_blank" rel="noopener">Instagram @stocks_economy</a></li>
        <li><a href="mailto:{MAIL}">csmin0718@gmail.com</a></li>
        <li><a href="{PORTAL}" target="_blank" rel="noopener">Polar 고객 포털</a></li>
      </ul>
    </div>
    <div class="fine">
      © 2026 The Faceless Threads Playbook · <a href="{T47}" target="_blank" rel="noopener">플레이북 — $47</a> · <a href="{T97}" target="_blank" rel="noopener">VIP — $97</a> · <a href="{T19}" target="_blank" rel="noopener">미니팩 — $19</a> · <a href="{TPRO}" target="_blank" rel="noopener">FormD Wire Pro — $79/월</a>
      <br>성과는 본인의 노력과 꾸준함에 따라 달라집니다. 교육·워크플로 툴킷이며 투자 조언이 아닙니다. Not affiliated with Meta, Threads, Instagram or the SEC.
      <br>
      <details style="margin-top:10px;border:0;padding:0;max-width:520px">
        <summary style="font-size:12.5px;padding:6px 0;font-family:var(--sans);font-weight:600;color:var(--muted)">마스터 키로 허브 열기</summary>
        <div class="master-form">
          <input id="masterKey" type="password" placeholder="마스터 키" autocomplete="off">
          <button id="masterKeyBtn" type="button">마스터 승인</button>
          <div class="err" id="masterErr"></div>
        </div>
      </details>
    </div>
  </div>
</footer>

<div class="float-cta">
  <b>무료 스타터 키트<small>훅 10 · 템플릿 1 · 프롬프트 3</small></b>
  <a class="btn rose" href="{T47}" target="_blank" rel="noopener">플레이북 — $47</a>
</div>
'''


def master_hub_ko():
    return f'''
<!-- MASTER / VIP MEMBER HUB (only visible when master access is active) -->
<section id="master" class="master band-sand">
  <div class="wrap">
    <div class="chapter">
      <div class="no">M<small>Master hub</small></div>
      <div>
        <span class="kicker">MASTER / VIP MEMBER HUB · AUTO-APPROVED</span>
        <h2>마스터 계정 — <em>모든 자료</em> 한 곳에서.</h2>
        <p class="lead" style="margin-top:16px">결제 없이 열리는 오너 전용 허브입니다. 이 기기에 마스터 승인이 저장되어 있습니다 (<code>localStorage.tp_master = 1</code>).</p>
      </div>
    </div>

    <div class="master-grid">
      <div class="master-card">
        <div class="mc-tag">$97 · VIP SYSTEM</div>
        <h3>The Faceless Threads VIP System</h3>
        <p>가장 완성도 높은 올인원 번들. Polar에서 오너에게 수동 부여(Manually granted) 완료.</p>
        <ul>
          <li>플레이북 6모듈 PDF + 보너스 4종 + 엑셀 워크북</li>
          <li>AI 자동화 프롬프트 마스터팩 (워크플로 12 · 영·한)</li>
          <li>90일 콘텐츠 캘린더 (xlsx)</li>
          <li>프로필·퍼널 50문항 셀프 진단</li>
          <li>한국어판: 요약 · 훅 100 · 머니 스레드 30 · 프롬프트 · 체크리스트</li>
          <li>FormD Wire Pro 1개월 이용 가이드</li>
        </ul>
        <div class="links"><a href="{PORTAL}" target="_blank" rel="noopener">Polar 포털에서 다운로드</a><a href="{T97}" target="_blank" rel="noopener">결제 페이지 보기</a></div>
      </div>

      <div class="master-card">
        <div class="mc-tag">$47 · THE PLAYBOOK</div>
        <h3>The Faceless Threads Playbook</h3>
        <p>6모듈 가이드 + 보너스 4종 + 5탭 엑셀 워크북. Polar 수동 부여 완료.</p>
        <ul><li>01-The-Playbook-Guide.pdf / .md</li><li>Bonus-1-150-Data-Hooks.md</li><li>Bonus-2-50-Money-Threads.md</li><li>Bonus-3-25-DM-And-Reply-Scripts.md</li><li>Bonus-4-Threads-to-IG-1to5-System.md</li><li>Sample-FormD-Workflow.xlsx</li></ul>
        <div class="links"><a href="{PORTAL}" target="_blank" rel="noopener">Polar 포털에서 다운로드</a><a href="{T47}" target="_blank" rel="noopener">결제 페이지 보기</a></div>
      </div>

      <div class="master-card">
        <div class="mc-tag">$19 · MINI-PACK</div>
        <h3>The Threads Hook &amp; AI Prompt Mini-Pack</h3>
        <p>훅 150개 + AI 프롬프트 30개 + 템플릿 5개 + 한국어 보너스. Polar 수동 부여 완료.</p>
        <ul><li>01-The-Hook-Bank-150.md</li><li>02-30-AI-Prompts-Threads-Pack.pdf / .md</li><li>03-Thread-Starter-Templates.pdf / .md</li><li>04-AI-Prompts-30-KO.pdf / .md</li><li>05-Hooks-30-KO.pdf / .md</li></ul>
        <div class="links"><a href="{PORTAL}" target="_blank" rel="noopener">Polar 포털에서 다운로드</a><a href="{T19}" target="_blank" rel="noopener">결제 페이지 보기</a></div>
      </div>

      <div class="master-card">
        <div class="mc-tag">FREE · STARTER KIT</div>
        <h3>10-Hook &amp; Thread Starter Kit</h3>
        <p>누구나 무료로 받는 첫 칸. 마스터 허브에서 바로 내려받아 공유용으로 쓰세요.</p>
        <ul><li>한국어 PDF · MD (아래 링크)</li><li>English PDF · MD</li></ul>
        <div class="links"><a href="free/10-Hook-Thread-Starter-Kit-KO.pdf" download>KO PDF</a><a href="free/10-Hook-Thread-Starter-Kit-KO.md" download>KO MD</a><a href="free/10-Hook-Thread-Starter-Kit.pdf" download>EN PDF</a><a href="free/10-Hook-Thread-Starter-Kit.md" download>EN MD</a></div>
      </div>

      <div class="master-card">
        <div class="mc-tag">$79/MO · FORMD WIRE PRO</div>
        <h3>FormD Wire — Pro 라이선스</h3>
        <p>매일 SEC Form D·D/A 공개 공시 데이터 피드. 오너 라이선스(FDWPRO)는 Polar 수동 부여로 발급되어 있습니다.</p>
        <ul><li>사이트: csmin0718.github.io/formd-wire</li><li>Pro 잠금해제: app.html?license=1</li><li>일일 갱신: 08:00 · 16:00 KST</li></ul>
        <div class="links"><a href="{FDW}" target="_blank" rel="noopener">FormD Wire 열기</a><a href="{FDWAPP}?license=1" target="_blank" rel="noopener">Pro 라이선스 화면</a><a href="{PORTAL}" target="_blank" rel="noopener">Polar 라이선스 보기</a></div>
      </div>

      <div class="master-card">
        <div class="mc-tag">PROMO · ASSETS</div>
        <h3>홍보 카드 · 문구 패키지</h3>
        <p>소셜·커뮤니티 배포용 에디토리얼 자산. 클릭하면 바로 열립니다.</p>
        <ul><li>og-card-ko.png · og-card.png</li><li>card-ko-promo.png (1080×1080)</li><li>card-editorial-en.png · card-formd-week.png</li><li>ko/promo-copy-ko.md (한국어 카피)</li></ul>
        <div class="links"><a href="og-card-ko.png" target="_blank">OG KO</a><a href="card-ko-promo.png" target="_blank">KO 카드</a><a href="og-card.png" target="_blank">OG EN</a><a href="card-editorial-en.png" target="_blank">EN 카드</a><a href="ko/promo-copy-ko.md" target="_blank">카피 모음</a></div>
      </div>
    </div>

    <div class="master-keys">
      <table>
        <tr><td><b>FREE</b> · 스타터 키트</td><td>무료</td><td><code>csmin0718.github.io/threads-playbook/free/10-Hook-Thread-Starter-Kit-KO.pdf</code></td><td><button type="button" data-copy="https://csmin0718.github.io/threads-playbook/free/10-Hook-Thread-Starter-Kit-KO.pdf">복사</button></td></tr>
        <tr><td><b>$19</b> · 미니팩</td><td>$19</td><td><code>{T19}</code></td><td><button type="button" data-copy="{T19}">복사</button></td></tr>
        <tr><td><b>$47</b> · 플레이북</td><td>$47</td><td><code>{T47}</code></td><td><button type="button" data-copy="{T47}">복사</button></td></tr>
        <tr><td><b>$97</b> · VIP 시스템</td><td>$97</td><td><code>{T97}</code></td><td><button type="button" data-copy="{T97}">복사</button></td></tr>
        <tr><td><b>$79/월</b> · FormD Wire Pro</td><td>$79/mo</td><td><code>{TPRO}</code></td><td><button type="button" data-copy="{TPRO}">복사</button></td></tr>
        <tr><td><b>KO</b> · 한국어 페이지</td><td>—</td><td><code>{SITE}</code></td><td><button type="button" data-copy="{SITE}">복사</button></td></tr>
        <tr><td><b>EN</b> · English page</td><td>—</td><td><code>{SITE}en/</code></td><td><button type="button" data-copy="{SITE}en/">복사</button></td></tr>
      </table>
    </div>
    <p class="master-note"><b>다운로드 방법:</b> <a href="{PORTAL}" target="_blank" rel="noopener" style="color:var(--rose)">polar.sh/formd-wire/portal</a> → <b>csmin0718@gmail.com</b>으로 로그인 → Benefit Grants에 Playbook · Mini-Pack · VIP(수동 부여)와 FormD Wire Pro 라이선스가 있습니다. 각 상품의 File Downloads에서 ZIP을 내려받으세요.<br><b>마스터 링크:</b> <code>?master=1</code> 을 붙여 열면 이 기기에서 자동 승인됩니다. 키 입력은 페이지 맨 아래 “마스터 키로 허브 열기”.</p>
  </div>
</section>
'''


# =====================================================================
# ENGLISH PAGE
# =====================================================================
def body_en():
    return f'''
<div class="topline"></div>
<div class="master-bar">🔑 <b>MASTER ACCESS</b> · SCOTT CHOI — the Master / VIP Member Hub is open below <a id="masterLogout">Exit master</a></div>
<div id="successBar" class="success">🎉 Payment received — check your Polar receipt for your instant download link. Thank you!</div>

<header class="site">
  <div class="wrap nav">
    <a class="brand" href="#top"><span class="crest"></span><span><small>ISSUE 02 · VALUE LADDER</small><b>The Faceless Threads Playbook</b></span></a>
    <nav class="nav-links">
      <a href="#note">Editor's Note</a>
      <a href="#ladder">Value Ladder</a>
      <a href="#inside">Inside</a>
      <a href="#bonuses">Bonuses</a>
      <a href="#preview">Preview</a>
      <a href="#vip">VIP</a>
      <a href="#partner">Partner</a>
      <a href="#faq">FAQ</a>
    </nav>
    <div class="nav-right">
      <div class="seg-toggle" role="group" aria-label="Language">
        <a href="../" data-lang="ko">한국어</a>
        <a class="on" href="./" data-lang="en">EN</a>
      </div>
      <a class="nav-cta" href="{T47}" target="_blank" rel="noopener">Start — $47</a>
    </div>
  </div>
</header>

<main id="top">

<!-- HERO -->
<section class="hero">
  <div class="watermark" aria-hidden="true">02</div>
  <div class="wrap hero-grid">
    <div>
      <span class="kicker">ISSUE 02 · THE VALUE LADDER EDITION</span>
      <h1><span class="line">Grow on Threads.</span><span class="line"><em>Get paid daily.</em></span></h1>
      <p class="standfirst">The Faceless Threads Playbook is the system for growing a <b>faceless</b> Threads account with short, text-first posts — and turning the replies into clicks, DMs and digital sales. No camera. No video editing. No big following to start. About 20 minutes a day.</p>
      <div class="hero-cta">
        <a class="btn rose" href="{T47}" target="_blank" rel="noopener">Get the Playbook — $47</a>
        <a class="btn ghost" href="../free/10-Hook-Thread-Starter-Kit.pdf" download>Download the free Starter Kit</a>
      </div>
      <div class="btn-note"><span>Instant download</span><span>Free lifetime updates</span><span>English · 한국어</span></div>
      <div class="hero-meta"><span><b>6</b>modules</span><span><b>150</b>hooks</span><span><b>50</b>money threads</span><span><b>30</b>AI prompts</span><span><b>5</b>tiers</span></div>
    </div>
    <div class="hero-visual">
      <div class="issue-chip"><small>ISSUE</small>02</div>
      <div class="cover"><img src="../og-card.png" alt="The Faceless Threads Playbook — editorial ivory and rose-gold cover card"></div>
      <div class="cover-tag"><b>COVER · ISSUE 02</b>Free Starter Kit inside</div>
    </div>
  </div>
</section>

<!-- CONTENTS STRIP -->
<div class="contents">
  <div class="wrap">
    <a href="#note"><span class="cn">01</span><b>Editor's Note</b><span>Why it works</span></a>
    <a href="#ladder"><span class="cn">02</span><b>The Value Ladder</b><span>5 tiers</span></a>
    <a href="#inside"><span class="cn">03</span><b>Six Modules</b><span>Inside</span></a>
    <a href="#bonuses"><span class="cn">04</span><b>Four Bonuses</b><span>$158 value</span></a>
    <a href="#preview"><span class="cn">05</span><b>Real Previews</b><span>Look inside</span></a>
    <a href="#vip"><span class="cn">06</span><b>The VIP Atelier</b><span>$97 system</span></a>
  </div>
</div>

<!-- 01 EDITOR'S NOTE -->
<section id="note">
  <div class="wrap">
    <div class="chapter">
      <div class="no">01<small>Editor's note</small></div>
      <div>
        <span class="kicker">WHY THIS WORKS</span>
        <h2>Views are nice.<br><em>Sales</em> are better.</h2>
      </div>
    </div>
    <div class="two-col">
      <div>
        <p class="dropcap">Threads is a text-first platform. You do not need a face, a ring light or a video editor — you need a <b>hook</b> that makes a stranger stop, a <b>payoff</b> that makes them reply, and a <b>clear next step</b> when they ask “how?”.</p>
        <p>The problem for most people is not effort. It is not knowing what to write every morning, what to say when a post takes off, and how to turn attention into a real offer. The Playbook fixes all three with templates, a daily routine and a funnel that sits at the top of your profile.</p>
        <div class="pullquote">“The hook stops the scroll. The reply builds the reach. The 1/2 + 2/2 funnel makes the sale.”</div>
        <p>Every example in the kit uses <b>public, verifiable data</b> — SEC Form D filings, 13F holdings, daily briefings — because numbers give a faceless account instant credibility. One week of public filings is already a deep well of post ideas: the 7-day window of <b>Dec 12–18, 2026</b> contained <b>1,669 filings</b> and <b>$18.77B</b> in stated private offerings. Swap in your own niche numbers, or use the same workflow on the data we already track.</p>
      </div>
      <div>
        <div class="demo-box">
          <div class="cap"><span><b>Our example data</b> · real, public</span><span>SEC EDGAR</span></div>
          <div class="stat-grid">
            <div class="stat"><b>1,669</b><span>Form D filings</span></div>
            <div class="stat"><b>$18.77B</b><span>stated capital</span></div>
            <div class="stat"><b>1,059</b><span>new filings</span></div>
            <div class="stat"><b>634</b><span>first-time managers</span></div>
          </div>
          <div class="src">Source: SEC EDGAR Form D &amp; D/A filings, Dec 12–18, 2026. Amounts are self-reported; Form D is a notice of a private offering, not a closing. Public data only — not investment advice. <a href="{FDW}" target="_blank" rel="noopener">FormD Wire</a></div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- 02 VALUE LADDER -->
<section id="ladder" class="band">
  <div class="wrap">
    <div class="chapter">
      <div class="no">02<small>Value ladder</small></div>
      <div>
        <span class="kicker">CHOOSE YOUR PATH</span>
        <h2>Five rungs.<br><em>One path</em>.</h2>
        <p class="lead" style="margin-top:16px">Start with the free Starter Kit, then step up only when you need the next rung. Each one solves the single problem the rung below it cannot.</p>
      </div>
    </div>

    <div class="ladder">
      <article class="tier">
        <div class="t-no">No. 00</div>
        <span class="badge" style="visibility:hidden">Free</span>
        <h3>10-Hook Starter Kit</h3>
        <div class="t-sub">Starter Kit</div>
        <p class="t-desc">A free taste for anyone starting out on Threads. No email needed.</p>
        <ul class="t-list">
          <li>10 hooks (5 styles)</li>
          <li>1 fill-in 1/2 + 2/2 template</li>
          <li>3 AI prompts</li>
          <li>First 7-day plan</li>
        </ul>
        <div class="t-price">Free</div>
        <a class="btn ghost" href="../free/10-Hook-Thread-Starter-Kit.pdf" download>Download the PDF</a>
        <div class="t-note">Korean edition <a href="../free/10-Hook-Thread-Starter-Kit-KO.pdf" download style="color:var(--rose)">here</a></div>
      </article>

      <article class="tier">
        <div class="t-no">No. 01</div>
        <span class="badge" style="visibility:hidden">Entry</span>
        <h3>Hook &amp; AI Prompt Mini-Pack</h3>
        <div class="t-sub">Mini-Pack · $19</div>
        <p class="t-desc">The starter add-on that ends “what do I write today?”. Pairs with the Playbook.</p>
        <ul class="t-list">
          <li>150 hooks (10 categories)</li>
          <li>30 AI prompts (EN)</li>
          <li>5 thread starter templates</li>
          <li>Korean bonus: 30 prompts · 30 hooks</li>
        </ul>
        <div class="t-price">$19</div>
        <a class="btn ghost" href="{T19}" target="_blank" rel="noopener">Get the Mini-Pack — $19</a>
        <div class="t-note">Instant download · lifetime updates</div>
      </article>

      <article class="tier featured">
        <div class="t-no">No. 02</div>
        <span class="badge">Most chosen</span>
        <h3>The Faceless Threads Playbook</h3>
        <div class="t-sub">The Playbook · $47</div>
        <p class="t-desc">From growth to your first sale — 6 modules, 4 bonuses and an Excel workbook.</p>
        <ul class="t-list">
          <li>6-module guide PDF + Markdown source</li>
          <li>4 bonuses: 150 hooks · 50 money threads · 25 DM scripts · IG 1→5</li>
          <li>5-tab Excel workbook (100 real Form D filings)</li>
          <li>Free lifetime updates</li>
        </ul>
        <div class="t-price">$47</div>
        <a class="btn" href="{T47}" target="_blank" rel="noopener">Get the Playbook — $47</a>
        <div class="t-note">Build your first sales funnel in 30 days</div>
      </article>

      <article class="tier">
        <div class="t-no">No. 03</div>
        <span class="badge">Best value</span>
        <h3>The VIP System</h3>
        <div class="t-sub">The VIP System · $97</div>
        <p class="t-desc">Everything in the Playbook plus automation, diagnosis and the Korean edition.</p>
        <ul class="t-list">
          <li>Everything in the Playbook</li>
          <li>AI Automation Prompt Masterpack (12 workflows · EN + KO)</li>
          <li>90-Day Content Calendar (Excel)</li>
          <li>50-point Profile &amp; Funnel Self-Diagnosis</li>
          <li>Korean edition: summary · 100 hooks · 30 money threads · prompts</li>
          <li>FormD Wire Pro 1-month access guide</li>
        </ul>
        <div class="t-price">$97</div>
        <a class="btn ghost" href="{T97}" target="_blank" rel="noopener">Get the VIP System — $97</a>
        <div class="t-note">Korean edition · English edition</div>
      </article>

      <article class="tier">
        <div class="t-no">No. 04</div>
        <span class="badge" style="visibility:hidden">Recurring</span>
        <h3>FormD Wire Pro</h3>
        <div class="t-sub">Recurring · $79/mo</div>
        <p class="t-desc">The daily SEC Form D data feed that supplies your posts. Cancel anytime.</p>
        <ul class="t-list">
          <li>Structured SEC Form D / D/A feed</li>
          <li>CSV · JSON export</li>
          <li>Weekly briefings</li>
          <li>Pro license key (FDWPRO)</li>
        </ul>
        <div class="t-price">$79<small>/mo</small></div>
        <a class="btn ghost" href="{TPRO}" target="_blank" rel="noopener">Subscribe — $79/mo</a>
        <div class="t-note">Public filing facts only · not investment advice</div>
      </article>
    </div>

    <!-- comparison table -->
    <div class="ladder-table">
      <table class="cmp">
        <thead>
          <tr>
            <th>Tier comparison</th>
            <th>Starter<small>Free</small></th>
            <th>Mini-Pack<small>$19</small></th>
            <th>Playbook<small>$47</small></th>
            <th>VIP<small>$97</small></th>
            <th>Pro<small>$79/mo</small></th>
          </tr>
        </thead>
        <tbody>
          <tr><td>In one line</td><td>Taste</td><td>Starter add-on</td><td>Core system</td><td>All-in-one</td><td>Monthly data feed</td></tr>
          <tr><td>Threads hooks</td><td>10</td><td>150</td><td>150</td><td>150 + 100 Korean</td><td class="n">—</td></tr>
          <tr><td>AI prompts</td><td>3</td><td>30 (EN · KO)</td><td>10 (Module 06)</td><td>30 + 12 automation workflows</td><td class="n">—</td></tr>
          <tr><td>6-module guide PDF</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td><td class="y">✓</td><td class="n">—</td></tr>
          <tr><td>50 money threads</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td><td class="y">✓ <span style="font-size:11px;color:var(--muted)">+30 Korean</span></td><td class="n">—</td></tr>
          <tr><td>25 DM scripts</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td><td class="y">✓</td><td class="n">—</td></tr>
          <tr><td>Excel workbook</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td><td class="y">✓ <span style="font-size:11px;color:var(--muted)">+90-day calendar</span></td><td class="n">—</td></tr>
          <tr><td>Korean edition</td><td class="y">✓</td><td class="y">✓</td><td class="n">— <span style="font-size:11px;color:var(--muted)">(EN)</span></td><td class="y">✓</td><td class="n">—</td></tr>
          <tr><td>50-point self-diagnosis</td><td class="n">—</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td><td class="n">—</td></tr>
          <tr><td>FormD Wire Pro 1 month</td><td class="n">—</td><td class="n">—</td><td class="n">—</td><td class="y">✓</td><td class="y">✓ <span style="font-size:11px;color:var(--muted)">(subscription)</span></td></tr>
          <tr><td>Lifetime updates</td><td class="y">✓</td><td class="y">✓</td><td class="y">✓</td><td class="y">✓</td><td>While subscribed</td></tr>
          <tr><td>Price</td><td class="p">Free</td><td class="p">$19</td><td class="p">$47</td><td class="p">$97</td><td class="p">$79/mo</td></tr>
        </tbody>
      </table>
    </div>

    <!-- ORDER BUMP -->
    <div class="bump" id="bump">
      <input type="checkbox" id="bumpChk" aria-label="Add the Mini-Pack">
      <div>
        <div class="b-title">Order bump — add it to your Playbook</div>
        <div class="b-desc">Add the <b>Hook &amp; AI Prompt Mini-Pack</b> (+$19) and get 150 hooks, 30 AI prompts, 5 templates and the Korean bonus sheets instantly. It is the first add-on you will actually use after buying the core product.</div>
      </div>
      <div class="b-price">+$19</div>
      <div class="bump-extra">
        <p>Polar checks out one product at a time. Use the button below to add the Mini-Pack; both products then appear together in your Polar customer portal under the same email.</p>
        <a class="btn rose small" href="{T19}" target="_blank" rel="noopener">Add the Mini-Pack — $19</a>
      </div>
    </div>
  </div>
</section>

<!-- 03 INSIDE -->
<section id="inside">
  <div class="wrap">
    <div class="chapter">
      <div class="no">03<small>Inside</small></div>
      <div>
        <span class="kicker">SIX MODULES, STEP BY STEP</span>
        <h2>Six modules,<br><em>one workflow</em>.</h2>
        <p class="lead" style="margin-top:16px">From your first post to your first sale — written as a sequence you can run every day.</p>
      </div>
    </div>
    <div class="modules">
      <article class="module"><div class="m-no">01</div><h3>The Profile That Sells</h3><p>The name, bio, topic tags, one link and the pinned 1/2 + 2/2 funnel that turn visitors into clicks.</p></article>
      <article class="module"><div class="m-no">02</div><h3>Viral Posts on Repeat</h3><p>The 5 post types, the anatomy of a text hook, 15 hook formulas and the posting rules that protect your account.</p></article>
      <article class="module"><div class="m-no">03</div><h3>The Reply Engine</h3><p>Grow from zero by showing up in the right conversations — the 20-reply rule, reply-to-profile flow and what to do when a post takes off.</p></article>
      <article class="module"><div class="m-no">04</div><h3>Story Selling &amp; Sell Threads</h3><p>The 5-part story framework, proof posts with real public data, the 1/2 + 2/2 sell thread and soft CTAs that do not feel pushy.</p></article>
      <article class="module"><div class="m-no">05</div><h3>DMs That Close</h3><p>Turn warm replies into buyers with a 4-step DM flow, a pricing &amp; store checklist and the link-in-bio funnel.</p></article>
      <article class="module"><div class="m-no">06</div><h3>Your First 30 Days</h3><p>A week-by-week plan, the 8-step public-data workflow, 10 AI prompts and a 30-day content calendar.</p></article>
    </div>
  </div>
</section>

<!-- 04 BONUSES -->
<section id="bonuses" class="band">
  <div class="wrap">
    <div class="chapter">
      <div class="no">04<small>The vitrine</small></div>
      <div>
        <span class="kicker">FOUR BONUSES INCLUDED</span>
        <h2>Four bonuses,<br><em>$158 value</em>.</h2>
        <p class="lead" style="margin-top:16px">Each bonus removes one excuse: “I don't know what to write”, “I don't know what to sell”, “I don't know what to reply” and “I don't have time for Instagram”.</p>
      </div>
    </div>
    <div class="bonuses">
      <article class="bonus">
        <div class="bonus-top"><span class="bonus-tag">Bonus #1</span><span class="value">VALUE $37</span></div>
        <h3>The Hook Bank — 150 hooks</h3>
        <p>150 scroll-stopping hooks in 10 categories — number shock, contrarian, curiosity gap, story, list, before/after, question, timely, case study and soft sell. Pick one, fill in a real number and post. Most strong posts are a hook plus one sentence.</p>
      </article>
      <article class="bonus">
        <div class="bonus-top"><span class="bonus-tag">Bonus #2</span><span class="value">VALUE $47</span></div>
        <h3>50 Money Threads</h3>
        <p>50 fill-in-the-blank 1/2 + 2/2 posts that turn views into sales: 15 proof posts, 10 stories, 10 sell threads, 10 soft CTAs and 5 evergreen extras. The posts that make money, not just likes.</p>
      </article>
      <article class="bonus">
        <div class="bonus-top"><span class="bonus-tag">Bonus #3</span><span class="value">VALUE $37</span></div>
        <h3>The DM Closer — 25 scripts</h3>
        <p>Reply &amp; DM scripts that sell without being pushy: openers for “How?”, qualifying questions, answers to the 5 common objections, follow-ups and the post-sale sequence.</p>
      </article>
      <article class="bonus">
        <div class="bonus-top"><span class="bonus-tag">Bonus #4</span><span class="value">VALUE $37</span></div>
        <h3>Threads to IG: 1 → 5 System</h3>
        <p>Turn one winning thread into 5 pieces of Instagram content in about 20 minutes — cover card, carousel, quote graphic, Story and caption — plus the 5-tab Excel workbook with 100 real Form D filings.</p>
      </article>
    </div>
  </div>
</section>

<!-- 05 PREVIEW -->
<section id="preview">
  <div class="wrap">
    <div class="chapter">
      <div class="no">05<small>Look inside</small></div>
      <div>
        <span class="kicker">REAL PREVIEWS · NO FAKE SCREENSHOTS</span>
        <h2>Look inside<br><em>before you buy</em>.</h2>
        <p class="lead" style="margin-top:16px">No fake revenue screenshots. No invented testimonials. These are real pages from the bundle and real public data the workflow uses.</p>
      </div>
    </div>

    <div class="previews">
      <div>
        <div class="preview-card">
          <div class="cap"><span><b>Actual data card example</b> · 1080×1080</span><span>card-formd-week.png</span></div>
          <div class="inner"><img class="preview-img" src="../card-formd-week.png" alt="Example 1080x1080 data card: 1,669 Form D filings, $18.77B stated, one week" loading="lazy"></div>
        </div>

        <div class="preview-card" style="margin-top:18px">
          <div class="cap"><span><b>Real Form D feed excerpt</b> · workbook tab “FormD Feed (100 real)”</span><span>SEC EDGAR</span></div>
          <div class="inner">
            <div class="table-wrap">
              <table class="data">
                <thead><tr><th>Company / Fund</th><th>Filed</th><th>Strategy</th><th style="text-align:right">Target raise</th></tr></thead>
                <tbody>
                  <tr><td>Menlo Inflection V, L.P.</td><td>2026-12-14</td><td>Venture capital</td><td class="num">$2,000,000,000</td></tr>
                  <tr><td>Pearlmark Realty Senior Mortgage Partners I-C, L.L.C.</td><td>2026-12-17</td><td>Real estate</td><td class="num">$1,500,000,000</td></tr>
                  <tr><td>Asana Partners Fund IV, LP</td><td>2026-12-17</td><td>Private equity</td><td class="num">$1,500,000,000</td></tr>
                </tbody>
              </table>
            </div>
            <div class="src" style="padding-top:12px;color:var(--faint);font-size:12px;line-height:1.6">Rows are real filings from the Dec 12–18, 2026 window; amounts as filed (self-reported). Every row in the workbook links to its official SEC EDGAR filing. Not investment advice.</div>
          </div>
        </div>
      </div>

      <div>
        <div class="preview-card">
          <div class="cap"><span><b>What is inside the download</b></span><span>ZIP · instant</span></div>
          <div class="inner kit-list">
            <div class="kit-item"><div class="ic">PDF</div><div><b>01 · The Playbook Guide</b><span>6 modules · PDF + Markdown source</span></div></div>
            <div class="kit-item"><div class="ic">150</div><div><b>Bonus #1 · Hook Bank</b><span>150 hooks in 10 categories (.md)</span></div></div>
            <div class="kit-item"><div class="ic">50</div><div><b>Bonus #2 · 50 Money Threads</b><span>proof · story · sell · soft CTA (.md)</span></div></div>
            <div class="kit-item"><div class="ic">25</div><div><b>Bonus #3 · The DM Closer</b><span>openers · questions · objections · follow-ups · post-sale (.md)</span></div></div>
            <div class="kit-item"><div class="ic">1→5</div><div><b>Bonus #4 · Threads to IG</b><span>cover, carousel, quote, Story, caption (.md)</span></div></div>
            <div class="kit-item"><div class="ic">XLS</div><div><b>Sample-FormD-Workflow.xlsx</b><span>5 tabs · 100 real filings · 7-day plan · 150 hooks · weekly tracker</span></div></div>
          </div>
        </div>

        <div class="preview-card" style="margin-top:18px">
          <div class="cap"><span><b>Sample hooks</b> · from Bonus #1</span><span>1 of 150</span></div>
          <div class="inner">
            <div class="hook-sample"><small>01 · Number shock</small>$[X] just appeared in a public filing. Almost nobody noticed.</div>
            <div class="hook-sample"><small>02 · Contrarian</small>Everyone is watching [headline]. The filing says the money went somewhere else.</div>
            <div class="hook-sample"><small>03 · Curiosity gap</small>A [type] company just filed something I have never seen before.</div>
            <div class="hook-sample"><small>04 · Soft sell</small>I put the exact workflow I use every morning into one Playbook. Link in the pinned post.</div>
          </div>
        </div>

        <div class="preview-card" style="margin-top:18px">
          <div class="cap"><span><b>The 1/2 + 2/2 funnel</b> · Module 01</span><span>Anatomy</span></div>
          <div class="inner funnel-demo">
            <div class="funnel-post"><div class="tag">1/2 · MAIN POST</div><p>A private fund just said it wants $2,000,000,000.<br><br>Zero raised so far. First-ever Form D.<br><br>Here's what the filing tells you: 1/2</p></div>
            <div class="funnel-post"><div class="tag">2/2 · REPLY RIGHT AFTER</div><p>For those asking how 👇<br><a class="funnel-link" href="{SITE}en/" target="_blank" rel="noopener">csmin0718.github.io/threads-playbook/en/</a><br><br>2/2</p></div>
          </div>
          <div class="src" style="padding:0 20px 18px;color:var(--faint);font-size:12px">The link preview renders from this page's Open Graph image — the ivory &amp; rose-gold card at the top of this page. Pin the 1/2 to your profile.</div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- 06 VIP -->
<section id="vip" class="band-sand">
  <div class="wrap">
    <div class="chapter">
      <div class="no">06<small>The VIP atelier</small></div>
      <div>
        <span class="kicker">THE VIP SYSTEM · $97</span>
        <h2>Everything in one box —<br><em>the VIP System</em>.</h2>
        <p class="lead" style="margin-top:16px">The $97 VIP System is everything in the $47 Playbook plus automation, diagnosis and the Korean edition.</p>
      </div>
    </div>
    <div class="atelier">
      <div class="atelier-item"><div class="ai-no">01</div><div><h3>AI Automation Prompt Masterpack</h3><p>12 automation workflows (prompt chains) — a 15-minute daily content pipeline, public data → 10 posts, batch-30 writing day, comment &amp; DM triage, 1 thread → 5 Instagram pieces, weekly review and fact-check. English + Korean.</p></div></div>
      <div class="atelier-item"><div class="ai-no">02</div><div><h3>90-Day Content Calendar (Excel)</h3><p>90 days of themes, post types and hook angles, the 3-block daily rhythm, a 12-week metrics tracker and all promo links — run a quarter from one file.</p></div></div>
      <div class="atelier-item"><div class="ai-no">03</div><div><h3>50-Point Profile &amp; Funnel Self-Diagnosis</h3><p>Profile, pinned funnel, post quality, reply engine, offer &amp; checkout — scored out of 100, with a fix plan and quick wins for the lowest score.</p></div></div>
      <div class="atelier-item"><div class="ai-no">04</div><div><h3>Korean Edition (KO)</h3><p>Guide summary in Korean, 100 Korean Threads hooks, 30 Korean money-thread templates, automation prompts and the self-diagnosis checklist.</p></div></div>
      <div class="atelier-item"><div class="ai-no">05</div><div><h3>FormD Wire Pro 1-Month Access Guide</h3><p>How to claim one month of Pro (reply to your receipt), the 5-step daily data-to-post workflow, and 10 post angles from one week of Form D data.</p></div></div>
      <div class="atelier-item"><div class="ai-no">06</div><div><h3>The full Playbook included</h3><p>6-module guide PDF + 4 bonuses (150 hooks · 50 money threads · 25 DM scripts · IG 1→5) + the 5-tab Excel workbook.</p></div></div>
    </div>
    <div class="atelier-cta">
      <a class="btn rose" href="{T97}" target="_blank" rel="noopener">Get the VIP System — $97</a>
      <a class="btn ghost" href="../free/10-Hook-Thread-Starter-Kit.pdf" download>Free Starter Kit first</a>
    </div>
    <div class="btn-note" style="justify-content:center"><span>Instant download</span><span>Korean edition · English edition</span><span>Free lifetime updates</span></div>
  </div>
</section>

<!-- 07 RECURRING -->
<section id="pro" class="band">
  <div class="wrap">
    <div class="chapter">
      <div class="no">07<small>Recurring</small></div>
      <div>
        <span class="kicker">FORMD WIRE PRO · $79/MONTH</span>
        <h2>Fresh data every day,<br><em>every month</em>.</h2>
      </div>
    </div>
    <div class="two-col">
      <div>
        <p>FormD Wire Pro reads <b>SEC EDGAR Form D &amp; D/A filings</b> and delivers them as a structured daily feed with CSV/JSON export, weekly briefings and a Pro license key (FDWPRO). It is the tool that answers “what do I write today?” with a public filing.</p>
        <ul class="checklist">
          <li>A daily structured Form D · D/A feed with CSV · JSON export</li>
          <li>Weekly filing briefings and a free sample (latest 100 filings, 5-tab Excel)</li>
          <li>A Pro license key that unlocks the Pro view of the app</li>
          <li>Cancel anytime — $79/month, $790/year</li>
        </ul>
        <p style="font-size:12.5px;color:var(--faint);margin-top:16px">Public filing facts only. Not a recommendation, signal, stock rating or investment advice.</p>
      </div>
      <div class="demo-box" style="padding:30px">
        <div class="cap"><span><b>FormD Wire Pro</b> · monthly</span><span>Polar</span></div>
        <div class="stat-grid" style="margin-top:0">
          <div class="stat"><b>Daily</b><span>Form D · D/A feed</span></div>
          <div class="stat"><b>$79</b><span>per month</span></div>
          <div class="stat"><b>CSV · JSON</b><span>structured export</span></div>
          <div class="stat"><b>Anytime</b><span>cancel</span></div>
        </div>
        <div style="text-align:center;margin-top:22px">
          <a class="btn rose" href="{TPRO}" target="_blank" rel="noopener">Subscribe to FormD Wire Pro — $79/mo</a>
          <div class="btn-note" style="justify-content:center"><span>Monthly</span><span>Pro license key</span></div>
        </div>
        <div class="src">Site: <a href="{FDW}" target="_blank" rel="noopener">csmin0718.github.io/formd-wire</a> · view the free sample first</div>
      </div>
    </div>
  </div>
</section>

<!-- 08 WHO -->
<section id="who">
  <div class="wrap">
    <div class="chapter">
      <div class="no">08<small>Who it's for</small></div>
      <div>
        <span class="kicker">IS THIS FOR YOU?</span>
        <h2>It's for you<br><em>if…</em></h2>
      </div>
    </div>
    <div class="who">
      <div class="who-col yes">
        <h3 style="color:var(--rose)">This is for you if…</h3>
        <ul>
          <li>You want to grow on Threads <b>without showing your face</b> or making videos</li>
          <li>You sell, or want to sell, a digital product, a service or an affiliate offer</li>
          <li>You're posting but your views, clicks or sales are stuck</li>
          <li>You want a routine that fits around a job or kids — about 20 minutes a day</li>
          <li>You're new to Threads and want to start the right way</li>
        </ul>
      </div>
      <div class="who-col skip">
        <h3>Skip it if…</h3>
        <ul>
          <li>You want results overnight without doing the work</li>
          <li>You won't post for 30 days before judging the results</li>
          <li>You want a get-rich-quick promise — this is a workflow, not a guarantee</li>
          <li>You're looking for investment advice or stock tips (this kit is not that)</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<!-- 09 PRICING -->
<section id="pricing" class="band-sand">
  <div class="wrap center">
    <div class="chapter" style="text-align:left">
      <div class="no">09<small>The editor's pick</small></div>
      <div>
        <span class="kicker">EVERYTHING YOU GET TODAY</span>
        <h2>One playbook.<br><em>$47 once.</em></h2>
      </div>
    </div>
    <div class="price-card">
      <div class="top"><span>Editor's pick · today's offer</span><span>$47 ONE-TIME</span></div>
      <div class="price-row"><span>The Faceless Threads Playbook (full 6-module guide)</span><span>$47</span></div>
      <div class="price-row"><span>Bonus #1 — The Hook Bank (150 hooks, 10 categories)</span><span>$37</span></div>
      <div class="price-row"><span>Bonus #2 — 50 Money Threads</span><span>$47</span></div>
      <div class="price-row"><span>Bonus #3 — The DM Closer (25 scripts)</span><span>$37</span></div>
      <div class="price-row"><span>Bonus #4 — Threads to IG 1→5 System + Excel workbook</span><span>$37</span></div>
      <div class="price-total">
        <div><span class="old">$205</span><b style="font-size:13px;color:var(--muted);letter-spacing:.06em">TOTAL VALUE</b></div>
        <div class="now">$47</div>
      </div>
      <div class="price-cta">
        <a class="btn block" href="{T47}" target="_blank" rel="noopener">Get Instant Access — $47</a>
        <div class="btn-note" style="justify-content:center"><span>Secure checkout via Polar</span><span>Instant download</span><span>One-time payment</span></div>
        <div class="guarantee">Right after checkout you receive the full ZIP bundle: the PDF guide, four bonus files and the Excel workbook. Free lifetime updates — every new edition is yours. You can also add the <a href="#bump" style="color:var(--rose)">Mini-Pack (+$19)</a> before you buy.</div>
      </div>
    </div>
    <div class="btn-note" style="justify-content:center;margin-top:22px"><span>Want the complete system? <a href="{T97}" target="_blank" rel="noopener" style="color:var(--rose);font-weight:700">The VIP System — $97</a></span></div>
  </div>
</section>

<!-- 10 PARTNER -->
<section id="partner" class="band">
  <div class="wrap">
    <div class="chapter">
      <div class="no">10<small>The circle</small></div>
      <div>
        <span class="kicker">CREATOR PARTNER PROGRAM</span>
        <h2>Creators who sell with us —<br><em>The Circle</em>.</h2>
        <p class="lead" style="margin-top:16px">Already running a Threads, Instagram, newsletter or community audience? Share a personal referral code and earn on every sale.</p>
      </div>
    </div>
    <div class="partner-box">
      <div>
        <div class="commission">30%</div>
        <div class="commission-label">Every referred sale</div>
        <p style="margin-top:22px;color:var(--muted);font-size:14.5px">30% commission on referred sales of the Playbook ($47) and the VIP System ($97); 30% on the Mini-Pack ($19). Referrals are tracked by your personal code for <b>30 days</b> and paid monthly (PayPal or local bank transfer).</p>
        <div class="btn-note" style="color:var(--muted)"><span>Personal referral code</span><span>Promo cards &amp; copy pack</span><span>Monthly payout</span></div>
        <a class="btn rose" style="margin-top:20px" href="mailto:{MAIL}?subject=PARTNER%20%E2%80%94%20The%20Circle&body=Hi%2C%20I%27d%20like%20to%20apply%20to%20The%20Circle%20partner%20program.%0A%0A-%20Channel%20%2F%20audience%20size%3A%20%0A-%20Niche%3A%20%0A-%20Preferred%20code%3A%20">Apply — send an email</a>
      </div>
      <ol class="partner-steps">
        <li><span class="ps-no">01</span><div><b>Apply</b>Email <a href="mailto:{MAIL}?subject=PARTNER" style="color:var(--rose)">{MAIL}</a> with “PARTNER”, your channel and your topic.</div></li>
        <li><span class="ps-no">02</span><div><b>Get your code</b>Within one business day you receive a personal referral code and a promo card &amp; copy pack (EN/KO).</div></li>
        <li><span class="ps-no">03</span><div><b>Share &amp; get paid</b>Share with your code attached; we settle every month.</div></li>
      </ol>
    </div>
    <p style="max-width:820px;margin:22px auto 0;font-size:12.5px;color:var(--muted);text-align:center;line-height:1.7">Disclosure: affiliate posts must disclose the material connection at the top (“affiliate link included”). Income guarantees, investment recommendations and “guaranteed” claims are not allowed — sales promoted with them are not paid.</p>
  </div>
</section>

<!-- 11 FAQ -->
<section id="faq">
  <div class="wrap">
    <div class="chapter" style="grid-template-columns:1fr; text-align:center">
      <div>
        <span class="kicker" style="justify-content:center">QUESTIONS</span>
        <h2>Frequently asked questions</h2>
        <div class="orn" aria-hidden="true"><i></i></div>
      </div>
    </div>
    <div class="faq">
      <details open>
        <summary>Where should I start?</summary>
        <div class="a">Start with the free Starter Kit — 10 hooks, 1 template and 3 prompts. When you want more, step up: Mini-Pack ($19) → Playbook ($47) → VIP System ($97). Each rung solves one problem the rung below it cannot.</div>
      </details>
      <details>
        <summary>Is there a Korean version?</summary>
        <div class="a">Yes. The Korean site (this page in 한국어) and the free Starter Kit are in Korean; the Mini-Pack includes Korean prompt and hook bonus sheets; and the VIP System includes the Korean edition (guide summary, 100 hooks, 30 money-thread templates, prompts, checklist). The core Playbook is in English.</div>
      </details>
      <details>
        <summary>Which currency do I pay in?</summary>
        <div class="a">Checkout runs on Polar in US dollars (USD); your card provider converts to your currency. Korean won figures shown on the Korean page are approximate references and change with the exchange rate.</div>
      </details>
      <details>
        <summary>How do I get the free Starter Kit?</summary>
        <div class="a">Click <b>Download the free Starter Kit</b> — the PDF downloads immediately, with no email required. The Korean edition is <a href="../free/10-Hook-Thread-Starter-Kit-KO.pdf" download>here</a>.</div>
      </details>
      <details>
        <summary>What format are the files, and how do I receive them?</summary>
        <div class="a">Every product is a ZIP bundle (PDF, Markdown, Excel). Right after checkout you can download it on Polar, and the same link stays in your Polar receipt email and customer portal.</div>
      </details>
      <details>
        <summary>Refunds, help or questions about my order?</summary>
        <div class="a">Reply to your Polar receipt email or contact <a href="mailto:{MAIL}">csmin0718@gmail.com</a> and we'll help with the download or a refund question. Threads changes fast, so updated editions of the playbook and bonuses are included free.</div>
      </details>
      <details>
        <summary>How does the VIP 1-month FormD Wire Pro access work?</summary>
        <div class="a">Reply to your VIP receipt email with “VIP FormD Pro” (include your order ID). Within two business days you receive a Pro license key (FDWPRO). Enter it at <a href="{FDWAPP}?license=1" target="_blank" rel="noopener">app.html?license=1</a> to unlock the Pro view. No card required, no auto-renewal.</div>
      </details>
      <details>
        <summary>Do I need a Threads account? Will you create one for me?</summary>
        <div class="a">You create your own account — the kit does not create accounts, log in on your behalf or auto-post. It is a workflow toolkit that teaches you how to run your own account: posts, replies, DMs and the funnel.</div>
      </details>
      <details>
        <summary>Can I sell it as a partner?</summary>
        <div class="a">Yes. <b>The Circle</b> pays 30% commission on referred sales. Email <a href="mailto:{MAIL}?subject=PARTNER">csmin0718@gmail.com</a> with “PARTNER” and your channel. Affiliate posts must disclose the material connection.</div>
      </details>
      <details>
        <summary>Is this investment advice?</summary>
        <div class="a">No. This is an educational &amp; workflow toolkit about turning public data into text posts. It does not provide investment recommendations, trading signals or income guarantees. Check every number you publish against the primary public source.</div>
      </details>
    </div>
    <div class="disclaimer">Results depend on your own effort and consistency. Educational &amp; workflow toolkit only — not investment advice. Not affiliated with Meta, Threads, Instagram or the SEC. Data references are public SEC EDGAR Form D filings from the Dec 12–18, 2026 window; amounts are self-reported.</div>
  </div>
</section>

{master_hub_en()}
</main>

<footer>
  <div class="wrap foot">
    <div>
      <b class="fbrand">The Faceless Threads Playbook</b>
      <p style="margin-top:10px;max-width:360px">Grow on Threads without a face — and turn simple text posts into daily sales. Issue 02 · Value Ladder Edition.</p>
    </div>
    <div>
      <ul>
        <li><a href="#ladder">The Value Ladder</a></li>
        <li><a href="#vip">The VIP System</a></li>
        <li><a href="#partner">Partner — The Circle</a></li>
        <li><a href="{FDW}" target="_blank" rel="noopener">FormD Wire public data</a></li>
      </ul>
    </div>
    <div>
      <ul>
        <li><a href="https://www.threads.com/@stocks_economy" target="_blank" rel="noopener">Threads @stocks_economy</a></li>
        <li><a href="https://www.instagram.com/stocks_economy/" target="_blank" rel="noopener">Instagram @stocks_economy</a></li>
        <li><a href="mailto:{MAIL}">csmin0718@gmail.com</a></li>
        <li><a href="{PORTAL}" target="_blank" rel="noopener">Polar customer portal</a></li>
      </ul>
    </div>
    <div class="fine">
      © 2026 The Faceless Threads Playbook · <a href="{T47}" target="_blank" rel="noopener">Playbook — $47</a> · <a href="{T97}" target="_blank" rel="noopener">VIP — $97</a> · <a href="{T19}" target="_blank" rel="noopener">Mini-Pack — $19</a> · <a href="{TPRO}" target="_blank" rel="noopener">FormD Wire Pro — $79/mo</a>
      <br>Results depend on your own effort and consistency. Educational &amp; workflow toolkit only — not investment advice. Not affiliated with Meta, Threads, Instagram or the SEC.
      <br>
      <details style="margin-top:10px;border:0;padding:0;max-width:520px">
        <summary style="font-size:12.5px;padding:6px 0;font-family:var(--sans);font-weight:600;color:var(--muted)">Open the Master Hub with a key</summary>
        <div class="master-form">
          <input id="masterKey" type="password" placeholder="Master key" autocomplete="off">
          <button id="masterKeyBtn" type="button">Approve master</button>
          <div class="err" id="masterErr"></div>
        </div>
      </details>
    </div>
  </div>
</footer>

<div class="float-cta">
  <b>Free Starter Kit<small>10 hooks · 1 template · 3 prompts</small></b>
  <a class="btn rose" href="{T47}" target="_blank" rel="noopener">Playbook — $47</a>
</div>
'''


def master_hub_en():
    return f'''
<!-- MASTER / VIP MEMBER HUB (visible only with master access) -->
<section id="master" class="master band-sand">
  <div class="wrap">
    <div class="chapter">
      <div class="no">M<small>Master hub</small></div>
      <div>
        <span class="kicker">MASTER / VIP MEMBER HUB · AUTO-APPROVED</span>
        <h2>Master account — <em>everything</em> in one place.</h2>
        <p class="lead" style="margin-top:16px">Owner-only hub, open without payment. Master access is stored on this device (<code>localStorage.tp_master = 1</code>).</p>
      </div>
    </div>

    <div class="master-grid">
      <div class="master-card">
        <div class="mc-tag">$97 · VIP SYSTEM</div>
        <h3>The Faceless Threads VIP System</h3>
        <p>The all-in-one bundle. Manually granted to the owner in Polar.</p>
        <ul><li>Playbook 6 modules + 4 bonuses + Excel workbook</li><li>AI Automation Prompt Masterpack (12 workflows · EN + KO)</li><li>90-Day Content Calendar (xlsx)</li><li>50-point Profile &amp; Funnel Self-Diagnosis</li><li>Korean edition (summary · 100 hooks · 30 threads · prompts · checklist)</li><li>FormD Wire Pro 1-month guide</li></ul>
        <div class="links"><a href="{PORTAL}" target="_blank" rel="noopener">Download in Polar portal</a><a href="{T97}" target="_blank" rel="noopener">View checkout page</a></div>
      </div>

      <div class="master-card">
        <div class="mc-tag">$47 · THE PLAYBOOK</div>
        <h3>The Faceless Threads Playbook</h3>
        <p>6-module guide + 4 bonuses + 5-tab Excel workbook. Manually granted in Polar.</p>
        <ul><li>01-The-Playbook-Guide.pdf / .md</li><li>Bonus-1-150-Data-Hooks.md</li><li>Bonus-2-50-Money-Threads.md</li><li>Bonus-3-25-DM-And-Reply-Scripts.md</li><li>Bonus-4-Threads-to-IG-1to5-System.md</li><li>Sample-FormD-Workflow.xlsx</li></ul>
        <div class="links"><a href="{PORTAL}" target="_blank" rel="noopener">Download in Polar portal</a><a href="{T47}" target="_blank" rel="noopener">View checkout page</a></div>
      </div>

      <div class="master-card">
        <div class="mc-tag">$19 · MINI-PACK</div>
        <h3>The Threads Hook &amp; AI Prompt Mini-Pack</h3>
        <p>150 hooks + 30 AI prompts + 5 templates + Korean bonus sheets. Manually granted in Polar.</p>
        <ul><li>01-The-Hook-Bank-150.md</li><li>02-30-AI-Prompts-Threads-Pack.pdf / .md</li><li>03-Thread-Starter-Templates.pdf / .md</li><li>04-AI-Prompts-30-KO.pdf / .md</li><li>05-Hooks-30-KO.pdf / .md</li></ul>
        <div class="links"><a href="{PORTAL}" target="_blank" rel="noopener">Download in Polar portal</a><a href="{T19}" target="_blank" rel="noopener">View checkout page</a></div>
      </div>

      <div class="master-card">
        <div class="mc-tag">FREE · STARTER KIT</div>
        <h3>10-Hook &amp; Thread Starter Kit</h3>
        <p>The free first rung everyone gets — download and share it from here.</p>
        <ul><li>English PDF · MD (links below)</li><li>Korean PDF · MD</li></ul>
        <div class="links"><a href="../free/10-Hook-Thread-Starter-Kit.pdf" download>EN PDF</a><a href="../free/10-Hook-Thread-Starter-Kit.md" download>EN MD</a><a href="../free/10-Hook-Thread-Starter-Kit-KO.pdf" download>KO PDF</a><a href="../free/10-Hook-Thread-Starter-Kit-KO.md" download>KO MD</a></div>
      </div>

      <div class="master-card">
        <div class="mc-tag">$79/MO · FORMD WIRE PRO</div>
        <h3>FormD Wire — Pro license</h3>
        <p>Daily SEC Form D / D-A public filing feed. The owner license (FDWPRO) is manually granted in Polar.</p>
        <ul><li>Site: csmin0718.github.io/formd-wire</li><li>Unlock Pro: app.html?license=1</li><li>Daily refresh: 08:00 &amp; 16:00 KST</li></ul>
        <div class="links"><a href="{FDW}" target="_blank" rel="noopener">Open FormD Wire</a><a href="{FDWAPP}?license=1" target="_blank" rel="noopener">Pro license screen</a><a href="{PORTAL}" target="_blank" rel="noopener">View license in Polar</a></div>
      </div>

      <div class="master-card">
        <div class="mc-tag">PROMO · ASSETS</div>
        <h3>Promo cards &amp; copy pack</h3>
        <p>Editorial assets for social &amp; community distribution. Click to open.</p>
        <ul><li>og-card.png · og-card-ko.png</li><li>card-ko-promo.png (1080×1080)</li><li>card-editorial-en.png · card-formd-week.png</li><li>ko/promo-copy-ko.md (Korean copy)</li></ul>
        <div class="links"><a href="../og-card.png" target="_blank">OG EN</a><a href="../card-editorial-en.png" target="_blank">EN card</a><a href="../og-card-ko.png" target="_blank">OG KO</a><a href="../card-ko-promo.png" target="_blank">KO card</a><a href="../ko/promo-copy-ko.md" target="_blank">Copy pack</a></div>
      </div>
    </div>

    <div class="master-keys">
      <table>
        <tr><td><b>FREE</b> · Starter Kit</td><td>Free</td><td><code>csmin0718.github.io/threads-playbook/free/10-Hook-Thread-Starter-Kit.pdf</code></td><td><button type="button" data-copy="https://csmin0718.github.io/threads-playbook/free/10-Hook-Thread-Starter-Kit.pdf">Copy</button></td></tr>
        <tr><td><b>$19</b> · Mini-Pack</td><td>$19</td><td><code>{T19}</code></td><td><button type="button" data-copy="{T19}">Copy</button></td></tr>
        <tr><td><b>$47</b> · Playbook</td><td>$47</td><td><code>{T47}</code></td><td><button type="button" data-copy="{T47}">Copy</button></td></tr>
        <tr><td><b>$97</b> · VIP System</td><td>$97</td><td><code>{T97}</code></td><td><button type="button" data-copy="{T97}">Copy</button></td></tr>
        <tr><td><b>$79/mo</b> · FormD Wire Pro</td><td>$79/mo</td><td><code>{TPRO}</code></td><td><button type="button" data-copy="{TPRO}">Copy</button></td></tr>
        <tr><td><b>EN</b> · English page</td><td>—</td><td><code>{SITE}en/</code></td><td><button type="button" data-copy="{SITE}en/">Copy</button></td></tr>
        <tr><td><b>KO</b> · Korean page</td><td>—</td><td><code>{SITE}</code></td><td><button type="button" data-copy="{SITE}">Copy</button></td></tr>
      </table>
    </div>
    <p class="master-note"><b>How to download:</b> open <a href="{PORTAL}" target="_blank" rel="noopener" style="color:var(--rose)">polar.sh/formd-wire/portal</a> → sign in with <b>csmin0718@gmail.com</b> → Benefit Grants lists Playbook · Mini-Pack · VIP (manually granted) and the FormD Wire Pro license. Use File Downloads on each product for the ZIP.<br><b>Master link:</b> add <code>?master=1</code> to open with auto-approval on this device. The key form is at the bottom of the page (“Open the Master Hub with a key”).</p>
  </div>
</section>
'''


KO_TITLE = '포 페이스 스레드 플레이북 — 얼굴 없이, 짧은 글로 스레드를 키우고 매일 파는 법'
KO_DESC = ('포 페이스 스레드 플레이북: 6모듈 워크플로, 훅 150개, 머니 스레드 50개, DM 스크립트 25개, 30일 플랜, 5탭 엑셀 워크북. '
           '무료 스타터 키트부터 $19 미니팩 · $47 플레이북 · $97 VIP · $79/월 FormD Wire Pro까지. 교육·워크플로 툴킷이며 투자 조언이 아닙니다.')
EN_TITLE = 'The Faceless Threads Playbook — Turn simple text posts into views and daily sales'
EN_DESC = ('The Faceless Threads Playbook: 6 modules, 150 hooks, 50 money threads, 25 DM scripts, a 30-day plan and a 5-tab Excel workbook. '
           'Free Starter Kit, $19 Mini-Pack, $47 Playbook, $97 VIP System and $79/mo FormD Wire Pro. Educational & workflow toolkit only — not investment advice.')


def main():
    ko_html = head('ko', './', KO_TITLE, KO_DESC, f'{SITE}og-card-ko.png', SITE, AUTO_REDIRECT) + '\n<body>\n' + body_ko() + '\n' + SCRIPT + '\n</body>\n</html>\n'
    (ROOT / 'index.html').write_text(ko_html, encoding='utf-8')

    en_dir = ROOT / 'en'
    en_dir.mkdir(exist_ok=True)
    en_html = head('en', '../', EN_TITLE, EN_DESC, f'{SITE}og-card-en.png', f'{SITE}en/') + '\n<body>\n' + body_en() + '\n' + SCRIPT + '\n</body>\n</html>\n'
    (en_dir / 'index.html').write_text(en_html, encoding='utf-8')

    ko_dir = ROOT / 'ko'
    ko_dir.mkdir(exist_ok=True)
    (ko_dir / 'index.html').write_text(
        '<!DOCTYPE html>\n<html lang="ko">\n<head>\n<meta charset="utf-8">\n'
        '<title>포 페이스 스레드 플레이북 — 한국어</title>\n'
        '<link rel="canonical" href="https://csmin0718.github.io/threads-playbook/">\n'
        '<meta http-equiv="refresh" content="0; url=../">\n'
        '<script>location.replace("../" + location.search + location.hash);</script>\n'
        '</head>\n<body style="font-family:sans-serif;background:#FAF7F2;color:#241E1C;text-align:center;padding:80px 20px">'
        '<p>한국어 페이지는 <a href="../" style="color:#9A5D4E">여기</a>로 이동했습니다.</p></body>\n</html>\n', encoding='utf-8')

    print('index.html', (ROOT / 'index.html').stat().st_size)
    print('en/index.html', (en_dir / 'index.html').stat().st_size)
    print('ko/index.html', (ko_dir / 'index.html').stat().st_size)


if __name__ == '__main__':
    main()
