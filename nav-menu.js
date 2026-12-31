/* 全站共用顶部下拉菜单：只改这一个文件，所有页面同步生效 */
(function () {
  var NAV = [
    ['index.html', '主页'],
    ['portfolio.html', '作品集'],
    ['resume.html', '履历'],
    ['collaboration.html', '合作'],
    ['contact.html', '联系']
  ];
  var host = document.getElementById('menu');
  if (!host) return;
  host.innerHTML = NAV.map(function (it) {
    return '<a href="' + it[0] + '">' + it[1] + '</a>';
  }).join('');
})();
