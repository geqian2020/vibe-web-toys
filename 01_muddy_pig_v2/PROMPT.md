# EP01 · 魔改 3D 洗泥猪 2.0（`01_muddy_pig_v2`）一行提示词与源码说明

> 打开 [index.html](./index.html)（或便携单文件 [muddy_pig_v2.html](./muddy_pig_v2.html)）即可在手机/电脑浏览器直接开玩，**零构建、零后端、单个 HTML 文件**。

---

## 一、底层通用规则书

先将仓库根目录的 [GAME_RULES.md](../GAME_RULES.md) 交给任意 AI 编程助手（Codex / Claude Code / TRAE / 豆包工作等）作为系统约束，锁死：
- 严格单个 `index.html`（内联全部 CSS/JS，无 `package.json`、无打包）；
- 国内多源 Three.js CDN 自动容错；
- 9:16 竖屏触屏 + PC 鼠标双端适配；
- Web Audio 合成音效 + 浏览器中文语音播报。

---

## 二、本期「一行提示词」（直接复制即可复刻或二次魔改）

```text
请严格按 GAME_RULES.md 单文件零构建规则，用 Three.js 做一个 9:16 竖屏 3D 洗泥猪解压小游戏：程序化建模圆润蜜桃粉小猪 + 高压水枪实时 UV 冲泥，冲水时触发软体肉感 Q 弹抖动、泥水顺身流痕、滑落水珠滴入澡盆激起扩散涟漪与眯眼笑表情；加入「泡泡洗车机」模式裹满奶盖泡沫再冲净；清洁度到 99.9% 时在耳朵后藏一块带红圈提示的顽固泥点；冲到 100% 爆发满屏彩带，随机掉落赛博墨镜 / 黄金皇冠 / 甜心蝴蝶结三款隐藏皮肤，并用浏览器 speechSynthesis 中文语音道谢。输出单个 index.html。
```

---

## 三、如何本地试玩 / 二次修改
1. **电脑端**：直接双击 `index.html` 或 `muddy_pig_v2.html` 在 Chrome / Edge 中打开即可；
2. **手机端**：保存 `muddy_pig_v2.html` 后用系统浏览器（安卓浏览器 / iOS 文件 App → Safari）打开即玩；
3. **GitHub Pages 在线玩**：将整个 `web_toys/` 目录推送到你的 GitHub 公开仓库并开启 `Settings → Pages`，即可直接通过网页链接访问。
