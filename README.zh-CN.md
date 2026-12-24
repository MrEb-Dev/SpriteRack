# SpriteRack · 像素换装台

**[在线体验](https://mreb-dev.github.io/SpriteRack/)** · **[下载离线 ZIP](https://github.com/MrEb-Dev/SpriteRack/releases/download/v0.1.0/SpriteRack-v0.1.0.zip)** · **[反馈问题](https://github.com/MrEb-Dev/SpriteRack/issues/new?template=bug.md)**

[English](README.md) · MIT

标一次手部位置，预览多件装备，批量导出透明图集。下载后用现代浏览器打开 `index.html`，无需联网、安装或登录。内置样例全部由本地代码绘制，可点击“下载角色样例”保存原始动画。

![SpriteRack](demo.gif)

[MP4](demo.mp4) · [Sample](sample.png) · [Atlas](example-atlas.png) · [JSON](example.json)

## 操作

1. 切换三件装备，暂停在第 4 帧，对比固定握点与逐帧跟随的区别。
2. 先填写列数和行数，再导入透明 PNG。每格宽高均为 8–128 像素，最多 64 格，等距铺满，无分隔线和边距。
3. 在右图点击手部，再点“追踪未锁帧”。点击缩略图暂停，点右图或按方向键修正位置。手动调整自动锁定该帧，◆ 表示已锁定。取消勾选锁帧即可允许下次重算。
4. 添加装备 PNG 后，在装备架旁的单件装备预览图上点击握柄位置。移除不需要的装备。最多 8 件，单件不超过 96 × 96 像素。每张 PNG 不超过 8 MB。
5. 下载图集和 JSON。修改只保存在当前页面内存中。更换角色清空握点，还原示例会重置角色与装备。

## 导出格式

图集按装备顺序纵向排列，每件装备保留原始行列。每格会扩展透明边距。JSON 使用从零开始的像素坐标，左上为原点，向右向下为正。手部坐标相对原始单帧，加上 `sourceOffset` 即可得到导出单格中的握点，再减装备的握柄坐标可得装备左上角。图集已经合成装备，JSON 只保存元数据，不能恢复工程。

导出上限为 2400 万像素，最长边不超过 16384 像素。浏览器可能有额外限制。

## 局限与测试

自动追踪使用 7 × 7 局部像素匹配，仅估计平移。转身、遮挡、重复颜色和模糊画面需手工核对。装备以原尺寸、固定角度覆盖角色。未提供游戏引擎专用导入器。

可选测试依赖 Python、Pillow、Playwright 和 Google Chrome。运行 `python smoke.py` 验证样例握点、多行导入、锁帧、装备位置及 PNG 和 JSON 导出。

反馈问题时请附上浏览器、单帧尺寸、帧号及预期和实际坐标。仅分享有权公开的素材。
