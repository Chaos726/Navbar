/* 全站共用底部导航：只改这一个文件，所有页面同步生效 */
(function () {
  var NAV = [
    ['index.html', '主页'],
    ['portfolio.html', '作品'],
    ['resume.html', '履历'],
    ['bookmarks.html', '导航'],
    ['downloads.html', '下载'],
    ['collaboration.html', '合作'],
    ['contact.html', '联系'],
    ['sitemap.html', '网站地图']
  ];
  var host = document.getElementById('siteFooter');
  if (!host) return;
  var current = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
  var links = NAV.map(function (it) {
    var cls = it[0].toLowerCase() === current ? ' class="on"' : '';
    return '<a href="' + it[0] + '"' + cls + '>' + it[1] + '</a>';
  }).join('');
  host.innerHTML = '<div class="links">' + links + '</div>' +
    '<div class="copy">Copyright 2026 储涛涛 · 保留所有权利</div>';
})();
