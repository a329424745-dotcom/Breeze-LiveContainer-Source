# LiveContainer App Source

一个为 LiveContainer 及兼容源管理器准备的 iOS 软件源，目前收录 **Breeze、i短剧、HGhubX**。

## 添加软件源

将以下地址添加到 LiveContainer：

`https://raw.githubusercontent.com/a329424745-dotcom/Breeze-LiveContainer-Source/main/apps.json`

## 自动更新

GitHub Actions 每 6 小时检查各上游仓库的 GitHub Releases，也支持在 Actions 页面手动运行 **Sync LiveContainer app releases**。

生成器仅收录非 Draft、非 Prerelease 的正式 Release，并按各项目的 iOS IPA 文件命名规则匹配实际发布资产。版本按数字版本号降序排列，最新版本位于每个应用的 `versions[0]`。

## 收录应用

### Breeze

- Bundle ID：`com.zephyr.breeze`
- 最低 iOS 版本：`15.0`
- 上游项目：https://github.com/breeze-project-org/Breeze
- 收录正式版 iOS IPA。

### i短剧

- Bundle ID：`com.local.STV`
- 最低 iOS 版本：`16.0`
- 上游项目：https://github.com/my-name-is-alan/iDuanJu
- 收录正式版 iOS IPA。
- 上游 IPA 为未签名版本，需使用 TrollStore 或自签工具侧载。

### HGhubX

- Bundle ID：`com.hghubx.app`
- 上游项目：https://github.com/zxsos/HGhubX
- 收录正式版 iOS IPA（文件名格式：`HGhubX_<version>_ios.ipa`）。
- 上游 IPA 未签名，安装前需要自行签名。
- HGhubX 为非商业项目，请在使用前阅读上游仓库的 README 和许可证，并遵守项目方的使用要求及所在地法律。

## 手动生成

需要 Python 3，无第三方依赖：

```bash
python scripts/update_source.py
```
