涛涛的导航台 · 完整静态站
打包时间：2026-12-27
线上地址：http://www.chaos726.cn/

一、页面文件
index.html      首页（Apple 风格版：中英切换、天气卡、170 个站点入口）
nav.html        与 index.html 同内容（备用入口）
resume.html     简历页
demo.html       融资助手原型演示
tailwind.js     resume.html 依赖的样式库，必须与 resume.html 同级

二、字体（必须保留相对路径 fonts/）
fonts/navsans-sc.woff2   中文字体子集，716 字符、约 173KB、可变字重 300-900
fonts/chars.txt          子集字符清单（改文案后重新生成字体的依据）

三、工具
tools/make-font-subset.ps1   改文案后重新生成字体子集
  依赖：Python 3 + pip install fonttools brotli，字库用系统自带 C:\Windows\Fonts\NotoSansSC-VF.ttf

四、部署方式
把 index.html、nav.html、resume.html、demo.html、tailwind.js、README.txt 以及 fonts、tools 目录
整体放进站点根目录（如 /var/www/html），务必保留 fonts/navsans-sc.woff2 的相对路径，
否则会回退到系统字体（布局正常但字形不统一）。

五、外部依赖（需联网，无需 key）
天气：https://api.open-meteo.com（失败自动降级为“天气暂不可用”，不影响页面）
图标：各站点 favicon 与图片 CDN（阿里、字节 CDN、favicon.im 等）

六、备选风格（未上线，仅存档，不影响主站）
nav-mag.html    杂志编辑风
nav-dark.html   深色科技风