# 袖蝶 Helico 宠物

[袖蝶 Helico](https://github.com/run-bigpig/helico) 的桌宠资源仓库。在桌面应用的 **设置 → 宠物** 里选择「下载并使用」，也可以从 GitHub Releases 获取 ZIP。

| 宠物 | 角色 | 资源 |
| --- | --- | --- |
| **袖蝶 · 琥珀** · Helico · Amber | 黑橙蝶翼、奶白蕾丝裙和琥珀眼 | [图集](pets/helico-amber) · [下载](https://github.com/run-bigpig/helico-pets/releases/tag/helico-amber-v3.0.1) |
| **绀羽** · Indigo | 深蓝卷发、蓝白蝶瓣礼裙和蓝宝石眼 | [图集](pets/helico-indigo) · [下载](https://github.com/run-bigpig/helico-pets/releases/tag/helico-indigo-v1.0.0) |

[公开目录](catalog-v2.json) · [图集说明](docs/branding/pets/README.md) · [中文创作指南](docs/branding/pets/creating-your-pet.md) · [English creation guide](docs/branding/pets/creating-your-pet.en.md)

## 发布资源包

将图集和 `manifest.json` 放进 `pets/<宠物 ID>/`。提交后推送与清单匹配的 `<宠物 ID>-vX.Y.Z` 标签。GitHub Actions 会发布 ZIP、预览和 `SHA256SUMS`，并更新公开目录。可手动运行工作流检查打包。
