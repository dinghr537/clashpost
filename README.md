# 部落驿站 · 升级数据查询

**在线访问：[cocpost.com](https://cocpost.com)**

本项目是「部落驿站」（[lemonicy/clashpost](https://github.com/lemonicy/clashpost)）的继承项目，基于 VitePress 持续维护《部落冲突》升级数据查询站。

站点专注于升级数据查询，覆盖家乡、夜世界、部落都城及部分往期活动单位，支持中英文检索与黄金令牌减免切换。原站的安装包下载与攻略文章不再随本站构建。

## 本地运行与构建

环境要求：**Node.js 22+**（运行数据校验与单元测试另需 **Python 3**，仅使用标准库）。

```bash
# 安装依赖
npm ci

# 启动本地开发服务器（http://127.0.0.1:5174）
npm run docs:dev

# 构建静态站点（输出到 docs/.vitepress/dist）
npm run docs:build

# 本地预览构建产物
npm run docs:preview
```

## 数据校验与测试

修改单位数据、翻译或页面内容后，可运行以下检查：

```bash
# 数据一致性与本地图片检查
python3 -B scripts/check_synced_data.py
python3 -B scripts/check_local_images.py

# 单元测试（Python / Node）
python3 -B -m unittest discover -s tests
node --disable-warning=MODULE_TYPELESS_PACKAGE_JSON --test tests/*.mjs

# 中文展示与更新历史检查
node --disable-warning=MODULE_TYPELESS_PACKAGE_JSON scripts/check_chinese_ui.mjs
node --disable-warning=MODULE_TYPELESS_PACKAGE_JSON scripts/check_update_history.mjs
```

## 目录与相关文档

- `docs/upgrade/`：各单位升级数据页（Markdown）
- `docs/.vitepress/theme/assets/unit-data/`：单位同步数据（JSON）
- `scripts/`：数据核对、中文检查、图片检查与清单生成脚本
- `tests/`：数据结构、翻译与链接回归测试

更多维护细节见：

- [维护与发布流程](MAINTENANCE.md)
- [升级数据结构说明](UPGRADE_DATA_FORMAT.md)
- [待更新数据核对清单](docs/verification.md)
- [来源、署名与许可](NOTICE.md)

## 声明

- 本项目保留原「部落驿站」资料的作者署名与继承关系，原站攻略文章可在 [lemonicy/clashpost](https://github.com/lemonicy/clashpost) 或 Git 历史中查阅。
- 数据来源以部落驿站原资料、Supercell 官方公告、Clash of Clans Wiki 及 ClashKing Assets 为主，完整署名与许可范围见 [NOTICE.md](NOTICE.md)。
- 本项目与 Supercell 没有任何关联。
