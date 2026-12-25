# ffmpeg 像素级拼接参考

仅在需要"一张可分发单张 PNG"时使用（发微信、插文档、打印）。默认方案是 HTML/CSS（见 SKILL.md）。本机 PIL 不可用，所有图像操作用 ffmpeg / ffprobe。

## 1. 读取图片尺寸
```bash
ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "<图片路径>"
```

## 2. 尺寸对齐公式（关键）
`vstack`（竖叠）/`hstack`（横拼）要求参与的输入**宽高严格一致**，否则报错或错位。

以"左列上下两图 + 右列一图"为例，设：
- 标签带高 `band`（如 100px）
- 左列每图缩放后高 `H1 = 总高/2 - band`，宽 `W1`（按原图比例）
- 右列缩放后高 `H2 = 总高 - band`，宽 `W2`（按原图比例）

必须满足：左列两块各自 `H1 + band` 相加 = 右列 `H2 + band` = 总高。
实例：左列 1075×600 + 100 带 → 700 ×2 = 1400；右列 1875×1300 + 100 带 = 1400；横拼成 2950×1400。

## 3. 中文标签防乱码（必做）
不要把中文写进命令行（Git Bash 传中文会编码错）。做法：
1. 把每段文字写入 UTF-8 文本文件（如系统临时目录）：
   - `t1.txt` → `① 脸源 · image1`
   - `d1.txt` → `提供五官、白短发与二维线稿画风`
2. 用 `drawtext=textfile='C\:/路径/t1.txt'` 加载。
3. 字体用微软雅黑 `C:/Windows/Fonts/msyh.ttc`，在 filter 里路径冒号转义成 `C\:/Windows/Fonts/msyh.ttc`。

drawtext 常用参数：
- `fontsize=38:fontcolor=white`（标题）
- `fontsize=28:fontcolor=0xd6dce6`（说明，浅灰）
- `box=1:boxcolor=black@0.55:boxborderw=10`（压图上时加半透明底；用独立色带时不需要）
- `x=24:y=606`（坐标）

## 4. 完整命令模板（左叠两图 + 右一图，底部色带标签）
```bash
DST="<输出目录>"; F='C\:/Windows/Fonts/msyh.ttc'; T='C\:/Users/<用户>/AppData/Local/Temp'
ffmpeg -y -loglevel error \
 -i "$DST/ref1.png" -i "$DST/ref2.png" -i "$DST/result.png" \
 -filter_complex "\
[0:v]scale=1075:600,pad=1075:700:0:0:color=0x1a1a1a,drawtext=fontfile='$F':textfile='$T/t1.txt':fontsize=38:fontcolor=white:x=24:y=602,drawtext=fontfile='$F':textfile='$T/d1.txt':fontsize=28:fontcolor=0xd6dce6:x=24:y=654[b1];\
[1:v]scale=1075:600,pad=1075:700:0:0:color=0x1a1a1a,drawtext=fontfile='$F':textfile='$T/t2.txt':fontsize=38:fontcolor=white:x=24:y=602,drawtext=fontfile='$F':textfile='$T/d2.txt':fontsize=28:fontcolor=0xd6dce6:x=24:y=654[b2];\
[b1][b2]vstack=inputs=2[left];\
[2:v]scale=1875:1300,pad=1875:1400:0:0:color=0x1a1a1a,drawtext=fontfile='$F':textfile='$T/t3.txt':fontsize=38:fontcolor=white:x=24:y=1302,drawtext=fontfile='$F':textfile='$T/d3.txt':fontsize=28:fontcolor=0xd6dce6:x=24:y=1354[right];\
[left][right]hstack=inputs=2[out]" \
 -map '[out]' "$DST/拼接对比.png"
```

说明：
- `pad=宽:高:x:y:color` 在图片下方扩展出标签带（`y=0` 表示原图贴顶，底部留带）。
- `vstack=inputs=2` 竖叠左列两块，`hstack=inputs=2` 横拼左右两列。
- 标签带的 y 坐标：左列每块带从 600 到 700，标题 y≈602、说明 y≈654；右列带从 1300 到 1400，标题 y≈1302、说明 y≈1354。

## 5. 质检（大图必做）
大 PNG 直接读会 `Image too large`，先生成缩略图再读回：
```bash
ffmpeg -y -loglevel error -i "<成图>" -vf scale=1400:-2 -q:v 4 "<临时预览.jpg>"
```
用 ViewImage 读缩略图检查：拼接无缝、中文无乱码方块、标签在色带内不溢出、不遮挡画面。质检后删除临时预览。

## 6. 临时文件清理
标签 txt、缩略图 jpg 用完即删，只保留成品 PNG 与 HTML 页。删除用户目录文件走回收站流程，不永久删除。
