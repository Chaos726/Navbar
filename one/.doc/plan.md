# ONEOSPORTS 官网 · 交付计划

## 页面清单（3 语言 × 5 页）
| 页面 | 英文 | 日文 | 中文 |
| --- | --- | --- | --- |
| 首页 | index.html | index-ja.html | index-zh.html |
| 产品系列 | products.html | products-ja.html | products-zh.html |
| 制造与品质 | factory.html | factory-ja.html | factory-zh.html |
| 定制服务 | custom.html | custom-ja.html | custom-zh.html |
| 联系我们 | contact.html | contact-ja.html | contact-zh.html |

## 多语言
- 语言切换入口在每页左上角（logo 右侧），下拉提供 English / 日本語 / 中文，高亮当前语言
- 文件命名规则：英文为首页无后缀，日文后缀 -ja，中文后缀 -zh；切换后保持在同一页面
- 各语言导航、CTA 与页脚链接只指向同语言页面；页面 lang 分别为 en / ja / zh-CN
- 英文、日文价格使用 USD，中文版使用人民币（含税出厂参考价）
- HTML 注释中的结构锚点说明保留中文，仅用于编辑定位，不影响页面显示

## 视觉规范
- 底色 slate-950，强调色 lime-300，文字层级 white / white-60 / white-40
- 卡片：rounded-2xl / rounded-3xl + border-white/10 + bg-white/[0.03]
- 全部使用 Tailwind 工具类，无独立样式文件；脚本内联 IIFE，无 DOMContentLoaded

## 图片资源
分散在各页面顶部常量对象中统一回填，共 12 张（首屏、四个品类、面料、车间、团队、实验室、团队套装、训练场景）。

## 自检记录
一轮批量检查：五个页面均引用本地 Tailwind 运行时、脚本均为 IIFE 且不含 DOMContentLoaded、所有 data-img 键均有对应图片地址、qb 区域锚点完整。
