# Breeze LiveContainer Source

一个为 LiveContainer / AltStore / SideStore 准备的 Breeze iOS 软件源。

## 添加软件源

将下面的地址添加到兼容的源管理器：

\`https://raw.githubusercontent.com/a329424745-dotcom/Breeze-LiveContainer-Source/main/apps.json\`

## 自动更新

GitHub Actions 每 6 小时检查一次上游仓库 \`breeze-project-org/Breeze\` 的 Releases，也支持在 Actions 页面手动运行 **Sync Breeze iOS releases**。

生成器只收录非 Draft、非 Prerelease 的稳定版，并且只接受与 Release tag 版本完全匹配的 \`Breeze-iOS-v<version>.ipa\` 资产。版本按数字版本号降序排列，最新版本始终位于 \`versions[0]\`。

## 应用信息

- Bundle ID: \`com.zephyr.breeze\`
- 最低 iOS: \`15.0\`
- 上游: https://github.com/breeze-project-org/Breeze
- 输出: \`apps.json\`

## 手动生成

需要 Python 3，无第三方依赖：

\`\`\`bash
python scripts/update_source.py
\`\`\`
