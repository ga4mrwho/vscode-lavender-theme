# Lavender Dawn & Dusk

> 浅薰衣草白 + 三档亮度的配套深色主题，为长时间盯代码的眼睛准备的柔和配色。

![Lavender Dawn 预览](images/dawn-light.png)

一套主题，两种作息：白天用 **Lavender Dawn**（极浅薰衣草白底），夜里切 **Lavender Dusk**（深紫灰底），中间还有「深」和「浅」两档微调亮度。四个主题共享同一套色相与代码配色，切换时只有外壳明暗变化，代码观感连贯。

---

## 截图

浅色 —— Lavender Dawn

![Lavender Dawn](images/dawn-light.png)

深色三档（同一段代码，从左到右逐渐变亮）

![Lavender Dusk 三档亮度](images/dusk-3levels.png)

色板

![palette](images/palette.png)

---

## 主题列表

| 主题 | 类型 | 编辑器底色 | 侧边栏 | 状态栏 | 建议场景 |
|---|---|---|---|---|---|
| Lavender Dawn | 浅色 | `#F9F4FA` | `#F8F2FA` | `#EDE5F0` | 白天 / 强光环境 |
| Lavender Dusk（深） | 深色 | `#211B28` | `#261F2E` | `#2B2335` | 夜里关灯 |
| Lavender Dusk | 深色 | `#241E2C` | `#292232` | `#2F2639` | 默认，居中 |
| Lavender Dusk（浅） | 深色 | `#272130` | `#2C2536` | `#33293D` | 白天靠窗 / 屏幕偏暗 |

三档深色之间的差距是明度 ±0.014（HLS），文字颜色完全一致，因此切换不会影响阅读对比度。

### 代码配色

| 用途 | Dawn | Dusk |
|---|---|---|
| 正文 | `#4A3F57` | `#D6CDE2` |
| 注释（斜体） | `#7C8E89` | `#9A94A5` |
| Doxygen 标记 `@note` `@param` | `#8A5FB8` | `#CCABEC` |
| 类型 `uint8_t` / `class` | `#3E7FA8` | `#83C4E2` |
| 函数名 | `#4F5C9E` | `#A8BAFF` |
| 关键字 | `#7B5EA7` | `#CAAAF3` |
| 数字 | `#B0623C` | `#EA9C75` |
| 字符串 | `#5C8A5C` | `#9CCD9C` |

对比度（对编辑器底色）：Dawn 正文 11.4 / 注释 4.6；Dusk 正文 10.55 / 注释 5.51，均满足 WCAG AA。

---

## 安装

### 方式一：本地 VSIX（离线可用）

从 [Releases](https://github.com/ga4mrwho/vscode-lavender-theme/releases) 下载最新的 `*.vsix`，然后：

```bash
code --install-extension lavender-dawn-theme-0.3.0.vsix --force
```

或在 VS Code 里：扩展面板右上角 `...` → **从 VSIX 安装…**。

装完按 `Ctrl+Shift+P` → **重新加载窗口**。

### 方式二：从源码打包

仓库自带零依赖打包脚本（只用 Python 标准库，不需要 npm 联网）：

```bash
python package.py          # 产出 dist/lavender-dawn-theme-0.3.0.vsix
```

如果你更习惯官方工具链：

```bash
npx @vscode/vsce package
```

---

## 切换与搭配

切主题：`Ctrl+K` `Ctrl+T`，在浅色/深色列表里选。

想跟着系统自动切换明暗，在 `settings.json` 里加：

```json
{
  "window.autoDetectColorScheme": true,
  "workbench.preferredLightColorTheme": "Lavender Dawn",
  "workbench.preferredDarkColorTheme": "Lavender Dusk"
}
```

### 推荐配套（可选）

```jsonc
{
  "workbench.iconTheme": "material-icon-theme",   // 彩色文件图标
  "window.titleBarStyle": "custom",               // 标题栏并入编辑器，菜单内联
  "window.commandCenter": true,                   // 顶栏显示命令中心
  "window.menuBarVisibility": "compact",
  "editor.fontFamily": "'Maple Mono', Consolas, 'Microsoft YaHei', monospace",
  "editor.fontLigatures": true,
  "editor.lineHeight": 1.6
}
```

- **字体**：[Maple Mono](https://github.com/subframe7536/maple-font) —— 圆润的等宽字体，连字（`->`、`!=`、`>=`）好看，中文环境下和 Microsoft YaHei 混排也不违和。
- **图标**：[Material Icon Theme](https://marketplace.visualstudio.com/items?itemName=PKief.material-icon-theme)

---

## 自定义

主题就是一个 JSON，改完重新打包即可，不需要写代码：

| 想改什么 | 改哪里 |
|---|---|
| 整体背景明暗 | `themes/*.json` 里的 `editor.background`、`sideBar.background`、`statusBar.background`（三处一起调，否则会花） |
| 注释颜色 | `tokenColors` 中 `comment` 那条 |
| Doxygen `@note` | `tokenColors` 中 `comment.line.doxygen` 那条 |
| 选中/高亮 | `editor.selectionBackground`、`editor.lineHighlightBackground` |
| 边框 | `panel.border`、`sideBar.border`、`editorGroup.border` |

调深色三档的间距：每档的差值是 HLS 明度 ±0.014，改 `themes/lavender-dusk-*-color-theme.json` 里表面色即可。

---

## 文件结构

```
lavender-theme/
├── package.json                 扩展清单（4 个主题的注册）
├── package.py                   零依赖 VSIX 打包脚本
├── themes/
│   ├── lavender-dawn-color-theme.json
│   ├── lavender-dusk-deep-color-theme.json
│   ├── lavender-dusk-color-theme.json
│   └── lavender-dusk-soft-color-theme.json
├── images/                      截图与色板（README 用）
├── CHANGELOG.md
└── LICENSE
```

---

## 设计说明

底色不是随手调出来的：取色自一张真实的浅薰衣草 VS Code 截图（编辑器 `#F9F4FA`、活动栏 `#EDE5F2`、状态栏 `#EDE5F0`），再按同一色相推导出深色版。前景色因为原图有 JPEG 压缩与抗锯齿，无法逐 token 精确复原，按「底色锚定 + 自行设计协调前景」的方式重做，并逐条验证对比度。

深色版刻意保留了一点紫（而不是纯灰黑）：纯中性灰在低亮度下显得发绿发脏，带一点色相能让长时间阅读更舒服——但紫也不能多，多了就「闷」。三档亮度就是用来适配不同环境光的。

---

## License

[MIT](LICENSE) © 2026 ga4mrwho
