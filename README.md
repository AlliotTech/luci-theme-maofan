# MaoFan（猫点饭 OpenWrt 主题与家庭网络仪表盘）

专为 **OpenWrt / ImmortalWrt 24.10+（ucode LuCI）** 打造的现代极简主题与家庭网络仪表盘。  
设计目标：**克制、清晰、数据诚实、低闪存写入、移动端友好**，在不破坏原生菜单与系统配置的前提下，提供接近商业旗舰路由器的日常使用体验。

---

## 核心特性

- **极简主题外壳（`luci-theme-maofan`）**
  - 深浅双模式一键切换，全面统一 LuCI 原生二级页面（胶囊标签页、圆角卡片、无竖线表格、iOS 风格滑动开关、三级克制按钮体系与手机端响应式适配）。
  - 全屏随机风景壁纸 + 居中毛玻璃登录页：支持本地壁纸目录 → 内存缓存必应每日 1080P 风景池 → 4 套内置零体积流体渐变兜底，断网秒开不白屏。
  - 纯矢量字标与猫咪角标，自动读取固件发行版名称，也支持 UCI 自定义 `brand_title`。

- **家庭网络仪表盘（`luci-app-maofan`）**
  - **顶部实时 KPI**：下载（暖橙）/ 上传（青蓝）实时速率、连接数进度条（点击打开**实时连接明细弹窗**，支持按终端筛选、协议/状态过滤与搜索）、**四级 STUN NAT 类型探测**（自动穿透本地 Fake-IP，支持公网直连 / NAT1~NAT4 彩色分级与一键跳转 `mao.fan/mynat`）。
  - **流量趋势与上网信息**：支持 **15 分钟实时曲线 / 今日 24 小时 / 近 7 天** 原地切换；上网信息展示 PPPoE/DHCP 分色状态、WAN/公网 IPv4、默认网关、ICMP 网关延迟胶囊、独立 DNS 胶囊与 IPv6 状态。
  - **客户端与终端详情抽屉**：精准区分 **在线 / 离线** 客户端（支持 30 天历史离线记录与今日/本月流量切换）；点击任意设备打开右侧详情抽屉，查看实时速率与近 7 天柱状图、Wi-Fi 4/5/6/7 物理协商与信号评分、自定义设备名称/图标，并支持**抽屉内原地分配/解绑静态 IP**（自动联动 `luci-app-device-gateway`，未安装时自动降级读写原生 `dhcp`）。
  - **路由器硬件与物理接口**：CPU / 内存 / 存储 / CPU+Wi-Fi 双温度渐变健康条、流量加速 / BBR / FullCone 状态格、无线网络概览与底部全宽 RJ45 / SFP+ / USB 物理接口面板。
  - **轻量更新提醒**：浏览器端每 24 小时静默检查一次最新版本（默认 `https://mao.fan/openwrt/theme/latest.json`，也兼容 GitHub Releases API），有更新时顶部亮起微胶囊提示，平时零打扰。

- **低开销后台采集（`maofan-data`）**
  - 纯 `ucode` 实现的 `procd` 守护进程 `maofan-collector`，核心历史缓存驻留 `/tmp` 内存盘，每日统计按低频（6 小时 / 跨天 / 退出）原子落盘，保护路由器 Flash 寿命。

---

## 快速安装（OpenWrt / ImmortalWrt 24.10+）

### 方式一：下载 Release 中的三个 `.ipk` 安装（推荐）

从 [Releases](https://github.com/huladabang/luci-theme-maofan/releases) 下载最新版本的三个架构无关安装包并上传至路由器 `/tmp/`：

```sh
opkg update
opkg install /tmp/maofan-data_*.ipk /tmp/luci-app-maofan_*.ipk /tmp/luci-theme-maofan_*.ipk
```

启用 MaoFan 主题（或在 LuCI 界面 `系统 → 系统 → 语言和界面` 中选择 `Maofan`）：

```sh
uci set luci.main.mediaurlbase='/luci-static/maofan'
uci commit luci
```

> **依赖说明**：需要 `luci-base`、`ucode`（`fs` / `ubus` / `uci` / `socket` 模块）、`rpcd`、`ip-full`；推荐安装 `nlbwmon` 以启用每设备实时速率与今日/本月/7 天流量统计。
>
> **升级提醒**：请直接执行 `opkg install` 升级，**不要**对 `luci-theme-maofan` 使用 `--force-reinstall`（否则触发卸装脚本会重置默认主题回 Bootstrap）。

### 方式二：集成到源码编译

将本仓库 `packages/` 下的三个目录复制到 OpenWrt 源码树的 `package/maofan/`，在 `make menuconfig` 中勾选：

```text
CONFIG_PACKAGE_maofan-data=y
CONFIG_PACKAGE_luci-app-maofan=y
CONFIG_PACKAGE_luci-theme-maofan=y
CONFIG_PACKAGE_nlbwmon=y
```

### 本地打包 `.ipk`

```sh
python3 scripts/build-ipk.py
```

生成的三个 `.ipk` 位于 `dist/` 目录，可执行以下命令做自检：

```sh
python3 scripts/check-js.py
node --test tests/core.test.mjs
python3 tests/check_packages.py
```

---

## 可选配置（`/etc/config/maofan`）

```uci
config main 'main'
	option brand_title ''                                       # 留空自动读取固件名，可自定义如 'MaoWrt'
	option stun_host 'stun6.gou.fan'                            # STUN 检测服务器
	option stun_port '3478'
	option wan 'wan'                                            # 监控的 WAN 接口名
	option collector '1'                                        # 启用后台内存采集器
	option auto_nat '1'                                         # 启动/断线重连/换 IP/每 12 小时自动测 NAT
	option interval '3'                                         # 采样间隔（秒）
	option history_minutes '15'                                 # 实时曲线缓存时长（分钟）
	option wallpaper_mode 'bing'                                # 登录页壁纸：bing / local / gradient / custom
	option wallpaper_url ''                                     # wallpaper_mode='custom' 时的图片 API 地址
	option update_check '1'                                     # 浏览器端 24h 更新检查（设为 0 关闭）
	option update_url 'https://mao.fan/openwrt/theme/latest.json'
```

- **本地自定义登录页壁纸**：直接将 `.jpg` / `.jpeg` / `.png` / `.webp` 图片放入路由器 `/www/luci-static/maofan/background/`，登录页会自动优先随机轮播。

---

## 许可证与致谢

- 本项目代码采用 [Apache-2.0](LICENSE) 许可证开源。
- 保留了 OpenWrt 官方 `luci-theme-bootstrap` 底层兼容样式与署名（来源 `openwrt/luci` `openwrt-24.10` 分支），详情见 [NOTICE](NOTICE)。
