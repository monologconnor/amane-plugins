# amane-plugins

[Amane](https://github.com/sqzw-x/amane) 的社区插件. 由本仓库作者维护, Amane 项目不对其提供支持保证.

## 插件

| 插件 ID | 能力 | 适用类型 | 访问的站点 | 所需配置 |
|---|---|---|---|---|
| `monocon.shirouto_actor` | `actors` | 有码、素人 | `av-wiki.net`、`shiroutoname.com` | 无 |
| `monocon.uncensored_gallery` | `extrafanart` | 无码 | `show-channel.net`、`guide-channel.net`、`show-channel.com` | 无 |

两个插件都只提供单一字段, 不参与主聚合, 也不改动已有字段.

**`monocon.shirouto_actor`** — 两站目标一致 (补上被隐藏或改名前的真实出演者名), 覆盖面互补:
av-wiki 按番号揭晓艺名, 覆盖有码与素人; shiroutoname 只收素人系厂牌 (MGS / FANZA).
依次尝试, 命中即返回.

**`monocon.uncensored_gallery`** — 三个厂商 affiliate 站共用一套模板:
`show-channel.net` カリビアンコム / `guide-channel.net` HEYZO / `show-channel.com` 一本道.
三站番号形态互不重叠, 按形态选中对应站. 只取原图, 跳过缩略图与封面.

## 安装

下载对应版本的 zip, 在 Amane 的「设置 → 插件」里安装. 也可以解压到 `plugins/sources/<插件 ID>/` 后点「重新扫描」.

zip 与 Release 见 [Releases](../../releases).

装好之后, 到「设置 → 影片刮削 → 类型路由」把插件加进对应类型的来源列表, 它才会参与刮削.

## 依赖

两个插件都只用 Python 标准库与 `amane.plugin` 导出的接口, 不需要额外安装任何包.

## 打包

```bash
python3 scripts/pack.py
```

产物落在 `dist/`, 每个插件一个 zip, `plugin.py` 位于 zip 根目录.

## 致谢

插件接口与文档来自 [sqzw-x/amane](https://github.com/sqzw-x/amane).
