# amane-plugins

[Amane](https://github.com/sqzw-x/amane) 的社区插件. 由本仓库作者维护, Amane 项目不对其提供支持保证.

## 插件

| 插件 ID | 能力 | 适用类型 | 访问的站点 / 来源 | 所需配置 |
|---|---|---|---|---|
| `monocon.amazon_poster` | `poster_urls` | 有码 | `amazon.co.jp` | 可选 `prefer_largest`；宿主需提供 `zxing-cpp` |
| `monocon.db_online` | `extrafanart` | 有码 | DB Online API（默认 `http://172.16.1.129:9090`） | `password`；可选 `min_interval_seconds` |
| `monocon.dmm_wayback` | 标题/演员/厂商/剧情/海报/剧照等 | 有码 | `web.archive.org` 的 DMM 历史快照 | 无 |
| `monocon.javdb_api` | 标题/演员/厂商/剧情/剧照等 | 有码 | JavDB App API | 需要 `state.json` 登录态 |
| `monocon.shirouto_actor` | `actors` | 有码、素人 | `av-wiki.net`、`shiroutoname.com` | 无 |
| `monocon.uncensored_gallery` | `extrafanart` | 无码 | `show-channel.net`、`guide-channel.net`、`show-channel.com` | 无 |
| `nas.local` | 本机文件播放 | — | 宿主机上已被索引的视频文件 | 无 |

### 说明

- **`monocon.amazon_poster`** — 补足 DMM 早期作品只有 147x200 的竖版海报。优先从封面展开图读取 EAN-13 条码，读不出时按演员名与标题检索 Amazon 商品，再用颜色直方图与结构相关性确认候选。`prefer_largest` 打开后会试完所有搜索词并在通过闸门的候选里取分辨率最大的一张。
- **`monocon.db_online`** — DB Online（javdb 代理）剧照兜底来源。其它来源拿不到全套高清剧照时才真正请求；需要宿主支持 `STILLS_FALLBACK` 调度 trait（Amane fork 已支持）。配置里的 `password` 是 DB Online 登录密码。
- **`monocon.dmm_wayback`** — 用 archive.org 的旧版 DMM 页面快照补全已下架作品；只在第二轮聚合（`NEEDS_PARTIAL`）执行，已有剧情时跳过。
- **`monocon.javdb_api`** — 通过 JavDB App JSON API 获取元数据。设备凭据与登录 token 存在运行数据目录的 `state.json`，需从已有环境迁移或按插件日志重新登录；该文件不入库。
- **`monocon.shirouto_actor`** — 两站目标一致（补上被隐藏或改名前的真实出演者名），覆盖面互补：av-wiki 按番号揭晓艺名，覆盖有码与素人；shiroutoname 只收素人系厂牌（MGS / FANZA）。依次尝试，命中即返回。
- **`monocon.uncensored_gallery`** — 三个厂商 affiliate 站共用一套模板：`show-channel.net` カリビアンコム / `guide-channel.net` HEYZO / `show-channel.com` 一本道。三站番号形态互不重叠，按形态选中对应站，只取原图。
- **`nas.local`** — 播放源插件。把条目已索引的本机视频作为播放流交给主机，同目录同名 `.srt` / `.vtt` 会列为字幕轨道。媒体文件路径需要让容器进程可访问。

## 安装

下载对应版本的 zip，在 Amane 的「设置 → 插件」里上传安装。也可以解压到 `plugins/sources/<插件 ID>/` 后点「重新扫描」.

zip 与 Release 见 [Releases](../../releases).

安装后还需要：

1. **来源路由**：到「设置 → 影片刮削 → 类型路由」把插件 ID 加入对应类型的来源列表（或字段优先级），插件才会参与刮削。
2. **插件配置**：
   - `monocon.amazon_poster` 若想优先取最大图，在插件设置里开启 `prefer_largest`。
   - `monocon.db_online` 填入 `password`，并确保服务能访问配置的基础地址（当前代码默认 `http://172.16.1.129:9090`）。
   - `monocon.javdb_api` 把原环境的 `state.json` 放到 `data/plugins/monocon.javdb_api/state.json`，或在插件环境重新完成设备/登录流程。
3. `nas.local` 属于播放源，不需要加入影片刮削路由；媒体库索引完成后在播放源中启用。

## 依赖

- `monocon.amazon_poster` 除了 `amane.plugin` 与标准库外，还使用主机提供的 `zxing-cpp`（读条码）和 Pillow。Amane fork 镜像已包含这两项；如果宿主没有 `zxing-cpp`，插件会加载失败。
- 其余插件只使用 Python 标准库、Pydantic 与 `amane.plugin` 导出的接口，不需要额外安装包。

## 打包

```bash
python3 scripts/pack.py
```

产物落在 `dist/`, 每个插件一个 zip, `plugin.py` 位于 zip 内的插件 ID 顶层文件夹中.

## Release

推送 `v*` tag 会触发 `.github/workflows/release.yml`：重新打包全部插件并把 zip 作为 Release 附件发布。

## 致谢

插件接口与文档来自 [sqzw-x/amane](https://github.com/sqzw-x/amane).
