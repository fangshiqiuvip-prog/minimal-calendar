# Minimal Local Calendar · 极简本地日历

[![License: MIT](https://img.shields.io/github/license/fangshiqiuvip-prog/minimal-calendar?color=2C7A59)](LICENSE)
[![Release](https://img.shields.io/github/v/release/fangshiqiuvip-prog/minimal-calendar)](https://github.com/fangshiqiuvip-prog/minimal-calendar/releases)
[![Live demo](https://img.shields.io/website?url=https%3A%2F%2Ffangshiqiuvip-prog.github.io%2Fminimal-calendar%2F&label=demo&up_message=online&down_message=offline)](https://fangshiqiuvip-prog.github.io/minimal-calendar/)
[![Stars](https://img.shields.io/github/stars/fangshiqiuvip-prog/minimal-calendar)](https://github.com/fangshiqiuvip-prog/minimal-calendar/stargazers)
[![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)](.)

**English** · [简体中文](#简体中文)

A single-file, offline Chinese calendar in your browser. No account, no sync, no build step, no dependencies — your data never leaves your device.

**▶ Live demo: [fangshiqiuvip-prog.github.io/minimal-calendar](https://fangshiqiuvip-prog.github.io/minimal-calendar/)**

![screenshot](screenshot.png)

## Why

Most calendars want you to sign up, sync to a server, or install a desktop app just to check a date. This project does exactly one thing:

> Open it, see the date, write a note, close it. Data stays in your browser. No signup, no network, no upload.

The whole application is one `index.html` — no framework, no bundler, no `npm install`.

## Features

- **3-week rolling grid** (21 days per screen), week starts on Monday
- **Week labels in the left gutter** — 上周 / 本周 / 下周, the current week accented
- **Chinese lunar calendar + 24 solar terms** — lunar day beside each date, solar terms highlighted in the accent color
- **Chinese public holidays** — statutory days tinted green, each named (元旦 / 春节 / 清明 / 劳动节 / 端午 / 中秋 / 国庆); make-up workdays show a small 「班」 badge; popular imported festivals (Christmas, Valentine's, Halloween) show their name without tinting
- **Auto-numbered entries** — every item on a day is numbered 1, 2, 3… by position, no time input to fill in
- **Drag to reorder** — press the number (or hold the text for 220 ms) and drag; order and numbering follow instantly
- **Per-day events** — click a day to open the inline editor; multiple entries per day, each with an optional second line
- **Done & highlight states** — tick an entry to strike it through and grey it out; mark it yellow to keep it in sight
- **Keyboard-first** — `←` / `→` to page, `T` for today, `Esc` to close
- **Local-only storage with triple redundancy**:
  - primary data in `localStorage`
  - last-saved copy kept for one-click rollback
  - 5 rotating snapshots that restore automatically if the main data disappears
  - plus an `IndexedDB` mirror
- **JSON import / export** for backups
- Works offline, on desktop and mobile browsers

## Quick start

Use the [live demo](https://fangshiqiuvip-prog.github.io/minimal-calendar/), or:

```bash
git clone https://github.com/fangshiqiuvip-prog/minimal-calendar.git
cd minimal-calendar
```

Then just open `index.html` in a browser — double-clicking works too. To serve it over HTTP (e.g. for phone access on your LAN):

```bash
python -m http.server 8000
```

## Project structure

```
.
├── index.html            # everything: HTML + CSS + JS
├── holidays.js           # public-holiday data (one entry per year)
├── lib/
│   └── solarlunar.min.js # lunar calendar / solar terms (third-party, see Credits)
├── calendar.ico          # favicon
├── icon.png              # app icon preview
├── screenshot.png        # screenshot used above
└── make_icon.py          # regenerates calendar.ico with Pillow (dev only)
```

## Holidays

`holidays.js` is plain data — the app reads it at load time, so a year can be updated without touching any code:

```js
window.HOLIDAYS = {
  version: '2027 已公布 · 2026-11-05',
  years: {
    2027: {
      days: { '2027-01-01': '元旦', '2027-02-05': '春节', /* … */ },
      work: ['2027-01-31', '2027-02-14', /* … */]
    }
  },
  foreign: { '02-14': '情人节', '10-31': '万圣夜', '12-25': '圣诞' }
};
```

A year with no entry yet falls back to the **statutory** days only (New Year's Day; Lunar New Year's Eve through day 3; Qingming; May 1–2; Dragon Boat; Mid-Autumn; Oct 1–3). Make-up workdays are never guessed, so a 3-day holiday is never shown as 7.

## Customize

- **Colors** — edit the `:root` custom properties at the top of `index.html` (`--accent`, `--line`, …)
- **Week start** — defaults to Monday; see `mondayOf()` and the weekday header
- **Weeks per screen** — set `WEEK_ROWS` (3 by default) and the `-7` offset in `startDate`
- **Icon** — `pip install pillow && python make_icon.py`

## Data format

Exported backups are a JSON object keyed by `YYYY-MM-DD`, each value an array of events:

```json
{
  "2026-12-07": [
    { "s": "bring the quarterly numbers to standup" },
    { "s": "reply to the client email", "d": true },
    { "s": "renew the domain", "c": "y" }
  ]
}
```

`s` is the event text (the only field that matters — an entry with no text is dropped), `d: true` marks it as done, `c: "y"` marks it as highlighted (yellow). An old `t` field is ignored by the UI and kept untouched in stored data for backward compatibility.

## Browser support

Tested on recent Chrome, Edge, Firefox and Safari. Requires `localStorage`, `IndexedDB` and CSS Grid.

## Credits

- Thanks to this great AI era — and to **DeepSeek**, a light for humanity. This project was written end to end with AI assistance.
- Lunar calendar and solar-term math by [solarlunar](https://github.com/jjonline/calendar.js) (Ajing / JJonline), kept verbatim in `lib/` under its original license
- System font stack only — no web fonts are downloaded

## License

[MIT](LICENSE) © 2026 fangshiqiu-love-carry

---

# 简体中文

一个**单文件、零安装、不联网**的中文日历网页。双击 `index.html` 就能用，数据只存在你自己的浏览器里。

**▶ 在线试用：[fangshiqiuvip-prog.github.io/minimal-calendar](https://fangshiqiuvip-prog.github.io/minimal-calendar/)**（数据依然只存在你本地浏览器）

## 为什么做这个

现有日历不是要登录账号，就是要联网同步，或者装一堆东西。这个项目只解决一件事：

> 打开就能看日期、记事情，关掉网页数据还在，不用注册、不用联网、不上传任何东西。

整个应用就是一个 `index.html`，没有构建步骤、没有框架、没有 npm 依赖。

## 功能

- **3 周滚动视图**（每屏 21 天），周一开始
- **左侧周标签**：上周 / 本周 / 下周，当前周用主题色标出
- **农历 + 二十四节气**：日期旁显示农历日、初一显示月份，节气用主题色标出
- **中国法定节假日**：放假日整格淡绿并标出节日名（元旦 / 春节 / 清明 / 劳动节 / 端午 / 中秋 / 国庆），调休上班日带一个「班」字角标；圣诞、情人节、万圣夜这类民间会过的国外节日只显示名字、不染色
- **自动序号**：每天的事项按顺序编号 1、2、3…，不用填时间
- **拖动排序**：按住序号直接拖，或按住文字停 0.2 秒再拖，顺序和编号立刻跟着变
- **事件记录**：点日期格弹出编辑面板，一天多条，可加第二行备注
- **完成与标黄**：每条事件可勾选完成（划杠变灰），也可标黄提醒，一眼看出哪件还没做
- **今天高亮**，当前选中格有描边
- **键盘操作**：`←` / `→` 翻页，`T` 回到今天，`Esc` 关闭面板
- **本地存储 + 三重保险**：
  - 主数据存 `localStorage`
  - 每次保存前留一份「上一次数据」，可一键回滚
  - 最近 5 份快照自动留存，主数据被清空时自动找回
  - 另外写入 IndexedDB 做冗余备份
- **导入 / 导出**：导出为 JSON 备份，恢复时可覆盖当前数据
- 中文界面，同时兼容桌面与移动端浏览器

## 快速开始

```bash
git clone https://github.com/fangshiqiuvip-prog/minimal-calendar.git
cd minimal-calendar
```

然后用浏览器打开 `index.html` 即可。也可以直接双击文件，或拖进浏览器窗口。

想放到手机/局域网访问，把整个目录丢进任意静态服务器即可，例如：

```bash
python -m http.server 8000
```

## 目录结构

```
.
├── index.html            # 全部逻辑与样式（HTML + CSS + JS 单文件）
├── holidays.js           # 节假日数据（一年一条，可自行更新）
├── lib/
│   └── solarlunar.min.js # 农历/节气计算库（第三方，见致谢）
├── calendar.ico          # 站点图标
├── icon.png              # 图标预览图
├── screenshot.png        # 界面截图
└── make_icon.py          # 用 Pillow 生成 calendar.ico 的脚本（开发用）
```

## 节假日数据

`holidays.js` 是纯数据，程序启动时读取，**更新某一年不用改任何代码**：

```js
window.HOLIDAYS = {
  version: '2027 已公布 · 2026-11-05',
  years: {
    2027: {
      days: { '2027-01-01': '元旦', '2027-02-05': '春节', /* … */ },
      work: ['2027-01-31', '2027-02-14', /* … */]
    }
  },
  foreign: { '02-14': '情人节', '10-31': '万圣夜', '12-25': '圣诞' }
};
```

某一年还没录入时，程序只按**法定日**兜底（元旦；春节除夕到初三；清明；劳动节 5/1–5/2；端午；中秋；国庆 10/1–10/3），**不会猜调休**，避免把 3 天假期显示成 7 天。

## 自定义

- **配色**：`index.html` 顶部 `:root` 里有 `--accent`（主色）、`--line` 等变量，改完立即生效
- **周起始日**：默认周一，逻辑集中在 `mondayOf()` 与星期标题栏
- **每屏周数**：改 `WEEK_ROWS`（默认 3），起始点由 `startDate` 里的 `-7` 决定
- **重新生成图标**：`pip install pillow` 后运行 `python make_icon.py`

## 数据格式

导出的备份是一个 JSON 对象，键为 `YYYY-MM-DD`，值为该日事件数组：

```json
{
  "2026-12-07": [
    { "s": "带季度数据去周会" },
    { "s": "给客户回邮件", "d": true },
    { "s": "续费域名", "c": "y" }
  ]
}
```

`s` 是事件正文（唯一必需的字段，空内容会被自动清掉），`d: true` 表示已完成（划杠变灰），`c: "y"` 表示标黄提醒。老数据里的 `t` 字段程序不再使用，但会原样保留，不影响读取。

## 浏览器兼容性

在 Chrome / Edge / Firefox / Safari 的较新版本上测试通过。依赖 `localStorage`、`IndexedDB`、CSS Grid。

## 致谢

- 感谢伟大的 AI 时代，感谢 **DeepSeek** 是人类之光 —— 这个项目从第一行代码到每次发版，都是在 AI 的协作下完成的
- 农历与节气换算使用 [solarlunar](https://github.com/jjonline/calendar.js)（作者 Ajing / JJonline），遵循其原始开源许可，文件原样保留在 `lib/` 下
- 字体使用系统字体栈，不加载任何网络字体

## 许可证

[MIT](LICENSE) © 2026 fangshiqiu-love-carry
