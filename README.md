# Game Interaction Atlas · 游戏交互设计图鉴

一屏一件事的游戏交互设计视觉网站。参考 [linjun-blog](https://wulinjun007.github.io/linjun-blog/) 的深色钴蓝编辑风格：大留白、克制排版、真实摄影，不用自绘插图。

在线访问：<https://linjunwu985-alt.github.io/game-interaction-atlas/>

## 结构

| 页面 | 内容 |
| --- | --- |
| `index.html` | 八屏首页：封面、七步回路、十个知识层、一个模式、图鉴入口、团队案例、补给舱实验、四个问题 |
| `gallery.html` | 30 张精选高清图鉴，7 个主题筛选，可键盘操作的大图浏览 |
| `atlas.html` | 知识库：10 个知识层、12 个设计模式、8 个团队案例、21 份原始资料；卡片弹层阅读，支持深链接 |
| `about.html` | 方法说明、图片与许可清单、项目链接 |

所有页面为静态 HTML / CSS / JS，不需要构建、后端或第三方追踪脚本；可直接双击 `index.html` 打开，也可由 GitHub Pages 从 `main` 分支根目录发布。

## 目录

- `assets/styles.css`：全站设计系统与响应式样式
- `assets/data.js`：知识层、模式、案例、资料（沿用原知识库的结构化内容）
- `assets/gallery-data.js`：30 张图鉴的图片映射、分类、说明与许可信息
- `assets/home.js` / `gallery.js` / `atlas.js` / `about.js`：页面交互
- `assets/img/`：本地化的精选摄影图片（WebP / JPG）
- `QA.md`、`V2-QA.md`：早期完整版知识库的调研与验收归档

## 图片与许可

- 29 张图片来自 [Unsplash](https://unsplash.com)，遵循 [Unsplash License](https://unsplash.com/license)。
- 1 张图片来自 [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Xbox_Adaptive_Controller_V%26A.JPG)：Xbox Adaptive Controller V&A，作者 Geni，遵循 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)（已裁切缩放）。
- 所有图片均为氛围与概念示意，不是任何游戏或厂商的官方画面；第三方游戏名称与资料归各自权利方所有。

完整清单见 `about.html#credits`。

## 本地验证

```sh
npm ci
npx playwright install chromium
npm test
```

测试会启动本地静态服务器，检查首页互动（回路、补给舱实验）、图鉴筛选与灯箱、知识库标签与弹层、响应式溢出及 axe 可访问性。
