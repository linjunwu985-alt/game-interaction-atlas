<p align="center">
  <a href="https://linjunwu985-alt.github.io/game-interaction-atlas/">
    <img src="online.svg" alt="在线访问 Game Interaction Atlas" height="56">
  </a>
</p>

# Game Interaction Atlas · 游戏交互技能图鉴

**七门游戏设计手艺，七张原创主视觉，七套能带走的图解与清单。每页只讲一个重点，不把知识堆在一起。**

- 在线网站：<https://linjunwu985-alt.github.io/game-interaction-atlas/>
- 源码仓库：<https://github.com/linjunwu985-alt/game-interaction-atlas>
- 旧版知识库（完整保留）：<https://linjunwu985-alt.github.io/game-interaction-atlas/legacy/>
- 设计语言参考：[LINJUN Blog](https://wulinjun007.github.io/linjun-blog/)（钴蓝极简、深空点阵地平线、编辑式大标题、左侧进度刻度、页脚描边字标）

![首页预览](assets/img/og/home.jpg)

## 一屏一门手艺，一页一张图

旧版 Game Interaction Atlas 把 10 个知识层、12 个设计模式、8 个案例、21 份资料和 20 个工作流放在同一个知识库中，适合查阅，却容易让第一次来的人迷失。这一版把内容重新编排成 **7 个独立页面**：

| # | 手艺 | 页面只回答 | 视觉主角 |
| --- | --- | --- | --- |
| 01 | 游戏系统设计 · 规则与意图 | 玩家面对什么选择，系统如何回应？ | 立在分岔路径尽头的规则之门 |
| 02 | 游戏界面与 UX · 界面与焦点 | 换一块屏幕、换一个手柄，还能找到下一步吗？ | 三块屏幕共享同一套 HUD 与焦点环 |
| 03 | 游戏手感与反馈 · 手感与反馈 | 按下按键后，多快、多清楚地感到「打中了」？ | 100ms 内的多层冲击与反馈通道 |
| 04 | 关卡与空间设计 · 关卡与空间 | 到得了终点吗？一路上走得顺、有起伏吗？ | 白盒浮岛、关键路径与节奏曲线 |
| 05 | ACT 战斗设计 · 战斗与节奏 | 看得懂、接得住、记得住吗？ | 光刃与 Boss 巨刃相撞、四色预警 |
| 06 | 对话与分支叙事 · 对话与分支 | 每个节点都有出口吗？重访会重复扣费吗？ | 书页上长出的对话节点树 |
| 07 | 快速原型与验证 · 原型与验证 | 唯一要回答的问题是什么？什么信号会让你砍掉它？ | 纸板火箭飞向 KEEP / KILL / REFACTOR |

每个技能页固定结构：**主视觉 → 核心图解 → 三步上手 → 验收清单 → 三份延伸参考 → 下一张图**。首页只做索引与入口；关于页只讲图源、方法与边界。

## 内容与图片

- **原创图解 14 张**：7 张主视觉 + 7 张核心图解，全部由 `scripts/art/` 下的 Python 脚本（仅标准库）手写 SVG 生成，不依赖外部图片或 AI 图片服务；可运行 `npm run art` 复现。文字随页面放大保持清晰。
- **精选参考 21 份**：每门手艺 3 份文章、官方规范、图库或视频，封面来自原站截图、YouTube 视频缩略图，或为无法自动截图的论文制作的导读封面；全部链回原始出处。
- **内容依据**：本机安装的 7 个游戏设计 skill（`game-designer`、`game-ui-ux`、`game-feel`、`level-design`、`act-combat-design`、`dialogue-systems`、`prototype-fast`），并与旧版 Atlas 的知识层与模式互相映射。
- **编辑框架而非标准**：图解中的数字、评分与预设（如 5–8 层反馈、0.7× 舒适跳距、五维标尺 22/25 自评）用于帮助思考与沟通，不是行业标准或实验结论。

完整来源、版权与授权说明见 [CREDITS.md](CREDITS.md)。

## 交互与视觉

- **视觉系统**：深色默认 / 浅色可切换；钴蓝 + 技能专属强调色；自托管 Roboto Variable + 系统中文字体；零外部字体请求。
- **首页主视觉**：手写 Canvas 点阵地平线（星点闪烁、扫描波、鼠标视差、点击涟漪），跟随主题切换并支持 `prefers-reduced-motion`。
- **编辑式首页**：大标题、七种手艺的交替图文展列、问题入口、滚动揭示、左侧 15 格进度刻度、底部描边字标。
- **技能页**：独立主题色、主视觉与核心图解点击放大（lightbox）、三步卡片、可保存进度的验收清单、一键复制 Markdown、重置勾选、上一张 / 下一张翻页。
- **搜索**：`⌘K` / `Ctrl K` / `/` 打开原生 `<dialog>` 搜索面板，支持 7 门手艺、21 份参考与旧版入口，方向键 + 回车选择。
- **响应式与无障碍**：语义化标题与地标、跳转正文、焦点可见、移动端全屏菜单、所有图片带 alt、减少动态效果适配、打印样式。
- **隐私**：纯静态、无后端、无第三方脚本、无追踪、无运行时网络请求（外部参考仅在你点击后离开本站）。

## 文件结构

```text
index.html                  首页（主视觉 + 七种手艺 + 问题入口）
skills/<slug>/index.html    7 个技能独立页面（构建产物）
about/index.html            图源与方法（构建产物）
404.html                    找不到页面（构建产物）
legacy/                     旧版知识库（原样保留）
assets/
  css/site.css              全站样式（主题、动效、响应式、打印）
  js/hero.js                首页点阵地平线 Canvas 引擎
  js/site.js                主题、菜单、搜索、lightbox、清单、揭示
  js/search-index.js        搜索索引（构建生成）
  art/                      14 张原创 SVG（主视觉 + 核心图解）
  img/refs/                 21 张外部参考封面（800×500 JPEG）
  img/og/                   首页与 7 个技能页的 1200×630 OG 卡片
  fonts/                    Roboto Variable woff2 + OFL 许可
src/
  data.mjs                  全站内容单一来源（技能、参考、关于页文案）
  build.mjs                 静态生成器（HTML、搜索索引、sitemap、robots、llms）
scripts/
  serve.mjs                 本地预览静态服务器
  make-og.mjs               生成 8 张 OG 卡片（需要 Playwright）
  art/                      14 张 SVG 的绘制脚本与主入口 build_art.py
tests/site.test.mjs         数据、资源、页面、链接与隐私自检
CREDITS.md                  图片与内容来源
```

## 本地运行

无需安装依赖即可构建与预览（Node.js ≥ 22）：

```bash
npm run build       # 重新生成首页、7 个技能页、关于页、搜索索引、sitemap 等
npm run preview     # http://127.0.0.1:4173/
npm test            # 7 组静态与数据自检
npm run art         # 重新生成 14 张原创 SVG（需要 python3，仅标准库）
```

可选：重新生成 OG 卡片（需要 Playwright）：

```bash
npm run og          # 输出到 assets/img/og/
```

本文档中的本地预览地址来自 `scripts/serve.mjs`，默认端口 4173；如被占用可用 `PORT=4399 npm run preview`。

## 修改内容

1. 改文字、清单、参考或技能：编辑 [`src/data.mjs`](src/data.mjs)。
2. 改页面结构与 SEO：编辑 [`src/build.mjs`](src/build.mjs)。
3. 改样式或交互：编辑 `assets/css/site.css`、`assets/js/site.js`、`assets/js/hero.js`。
4. 改插画：编辑 `scripts/art/` 中对应脚本（或 `build_art.py`），运行 `npm run art`。
5. 运行 `npm run build && npm test`，检查后提交并推送到 `main`。

## 部署

- GitHub Pages 直接从 `main` 分支根目录发布，`.nojekyll` 保留静态文件；无 GitHub Actions、无构建步骤、无自定义域名。
- 推送到 `main` 后等待 Pages 自动重建即可；旧版位于 `/legacy/`，不受影响。
- 页面内资源均使用相对路径，站点可整体迁移到任意静态托管或自定义域名；只有 canonical / OG 链接指向 GitHub Pages 地址。

## 许可

- 代码（`src/`、`scripts/`、`assets/js/`、`assets/css/` 等）：MIT，见 [LICENSE](LICENSE)。
- 原创图解、文案与编辑框架：供学习、讨论与评论引用，转载请注明出处并保留链接；外部封面、视频缩略图、游戏名称与商标归各自权利方所有，详见 [CREDITS.md](CREDITS.md)。
