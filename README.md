# 袖蝶 Helico 宠物

[袖蝶 Helico](https://github.com/run-bigpig/helico) 的社区桌宠资源仓库。桌面应用从本仓库读取 [宠物目录](catalog-v2.json)，并从 [Releases](https://github.com/run-bigpig/helico-pets/releases) 下载资源包。

目前目录提供「袖蝶 · 青翎」。已退役的「袖蝶 · 暮色」保留在发行记录中。

- [中文创作指南](docs/branding/pets/creating-your-pet.md) · [English creation guide](docs/branding/pets/creating-your-pet.en.md)
- [袖蝶模型与图集](docs/branding/pets/README.md)
- [资源包格式](docs/branding/pets/resource-packs.md)

## 发布资源包

将图集和 `manifest.json` 置于 `pets/<宠物 ID>/`，提交后推送与清单匹配的 `<宠物 ID>-vX.Y.Z` 标签。GitHub Actions 会生成并发布 ZIP、预览和 `SHA256SUMS`，再更新公开目录。手动运行工作流可以验证打包。
