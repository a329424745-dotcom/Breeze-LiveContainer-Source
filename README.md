# Breeze LiveContainer Source

一个为 LiveContainer / AltStore / SideStore 准备的 iOS 软件源，目前收录 **Breeze** 与 **i短剧**。

## 添加软件源

将下面的地址添加到兼容的源管理器：

`https://raw.githubusercontent.com/a329424745-dotcom/Breeze-LiveContainer-Source/main/apps.json`

## 自动更新

GitHub Actions 每 6 小时检查一次两个上游仓库的 Releases，也支持在 Actions 页面手动运行 **Sync Breeze source releases**。

生成器只收录非 Draft、非 Prerelease 的稳定版，并根据各项目的 iOS IPA 命名规则匹配实际 Release 资产。每个 App 的版本均按数字版本号降序排列，最新版本位于 `versions[0]`。

## 收录应用

### Breeze

- Bundle ID: `com.zephyr.breeze`
- 最低 iOS: `15.0`
- 上游: https://github.com/breeze-project-org/Breeze
- 只收录 `Breeze-iOS-v<version>.ipa`

### i短剧

- Bundle ID: `com.local.STV`
- 最低 iOS: `16.0`
- 上游: https://github.com/my-name-is-alan/iDuanJu
- 只收录 `STV-<version>b<build>-unsigned.ipa`
- 上游 IPA 为未签名版本，需 TrollStore 或自签工具侧载

## 手动生成

需要 Python 3，无第三方依赖：

```bash
python scripts/update_source.py
```
