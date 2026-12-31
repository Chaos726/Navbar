/* 全站共用顶部下拉菜单 + 顶部搜索条：只改这一个文件，所有页面同步生效 */
(function () {
  var NAV = [
    ['index.html', '主页'],
    ['portfolio.html', '作品集'],
    ['resume.html', '履历'],
    ['collaboration.html', '合作'],
    ['contact.html', '联系']
  ];
  var host = document.getElementById('menu');
  if (host) {
    host.innerHTML = NAV.map(function (it) {
      return '<a href="' + it[0] + '">' + it[1] + '</a>';
    }).join('');
  }

  /* ── 顶部搜索条（贴在导航灰线下方，间隔 10px） ── */
  function injectStyle() {
    if (document.getElementById('gsStyle')) return;
    var st = document.createElement('style');
    st.id = 'gsStyle';
    st.textContent = [
      '.gs-wrap{padding:10px 20px 0;}',
      '.gs-bar{display:flex;align-items:center;gap:8px;height:40px;padding:0 12px;border-radius:12px;background:#F2F2F4;}',
      '.gs-bar .gs-ico{width:16px;height:16px;flex:none;color:#86868B;}',
      '.gs-bar .gs-input{flex:1 1 auto;min-width:0;height:100%;border:0;outline:0;background:none;' +
        'font-family:inherit;font-size:14px;color:#1D1D1F;-webkit-appearance:none;}',
      '.gs-bar .gs-input::placeholder{color:#9A9AA0;}',
      '.gs-bar .gs-input::-webkit-search-cancel-button{-webkit-appearance:none;display:none;}'
    ].join('');
    document.head.appendChild(st);
  }

  function mount() {
    if (document.getElementById('gsTop')) return;
    if (document.body && document.body.hasAttribute('data-no-top-search')) return;
    if (/search(\.html)?$/i.test(location.pathname)) return;
    var hd = document.querySelector('header.nav');
    if (!hd || !hd.parentNode) return;

    injectStyle();

    var wrap = document.createElement('div');
    wrap.id = 'gsTop';
    wrap.className = 'gs-wrap';
    wrap.innerHTML =
      '<form class="gs-bar" role="search" action="search.html" method="get">' +
        '<svg class="gs-ico" viewBox="0 0 24 24" fill="none" aria-hidden="true">' +
          '<circle cx="11" cy="11" r="6.6" stroke="currentColor" stroke-width="2"></circle>' +
          '<path d="M16.2 16.6L21 21.2" stroke="currentColor" stroke-width="2" stroke-linecap="round"></path>' +
        '</svg>' +
        '<input class="gs-input" type="search" name="q" placeholder="搜索全站" autocomplete="off" ' +
          'enterkeyhint="search" aria-label="全站搜索">' +
      '</form>';

    hd.parentNode.insertBefore(wrap, hd.nextSibling);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mount);
  } else {
    mount();
  }
})();
