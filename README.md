# 极简本地日历 · Minimal Local Calendar

一个**单文件、零安装、不联网**的中文日历网页。双击 `index.html` 就能用，数据只存在你自己的浏览器里。

**▶ 在线试用：[fangshiqiuvip-prog.github.io/minimal-calendar](https://fangshiqiuvip-prog.github.io/minimal-calendar/)**（数据依然只存在你本地浏览器）

![screenshot](screenshot.png)

## 为什么做这个

现有日历不是要登录账号，就是要联网同步，或者装一堆东西。这个项目只解决一件事：

> 打开就能看日期、记事情，关掉网页数据还在，不用注册、不用联网、不上传任何东西。

整个应用就是一个 `index.html`，没有构建步骤、没有框架、没有 npm 依赖。

## 功能

- **4 周滚动视图**（每屏 28 天），周一开始
- **农历 + 二十四节气**：日期旁显示农历日、初一显示月份，节气用主题色标出
- **事件记录**：点日期格弹出编辑面板，一天多条，可加第二行备注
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
git clone https://github.com/<你的用户名>/<仓库名>.git
cd <仓库名>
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
├── lib/
│   └── solarlunar.min.js # 农历/节气计算库（第三方，见致谢）
├── calendar.ico          # 站点图标
├── icon.png              # 图标预览图
├── screenshot.png        # 界面截图
└── make_icon.py          # 用 Pillow 生成 calendar.ico 的脚本（开发用）
```

## 自定义

- **配色**：`index.html` 顶部 `:root` 里有 `--accent`（主色）、`--line` 等变量，改完立即生效
- **周起始日**：默认周一，逻辑集中在 `mondayOf()` 与星期标题栏
- **视图天数**：`render()` 里 `addDays(startDate, 27)` 控制每屏 28 天
- **重新生成图标**：`pip install pillow` 后运行 `python make_icon.py`

## 数据格式

导出的备份是一个 JSON 对象，键为 `YYYY-MM-DD`，值为该日事件数组：

```json
{
  "2026-12-07": [
    { "t": "上午 10:00 周会", "s": "带上季度数据" },
    { "t": "给客户回邮件", "s": "" }
  ]
}
```

`t` 是事件正文，`s` 是备注行。字段可选，缺失时按空处理。

## 浏览器兼容性

在 Chrome / Edge / Firefox / Safari 的较新版本上测试通过。依赖 `localStorage`、`IndexedDB`、CSS Grid。

## 致谢

- 农历与节气换算使用 [solarlunar](https://github.com/jjonline/calendar.js)（作者 Ajing / JJonline），遵循其原始开源许可，文件原样保留在 `lib/` 下
- 字体使用系统字体栈，不加载任何网络字体

## 许可证

[MIT](LICENSE) © 2026 CalendarApp contributors
