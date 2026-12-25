#!/usr/bin/env python3
"""把项目根目录的图片按映射表归档到分类子文件夹。

用法:
    python archive_images.py <项目根目录> [--task-name 任务名称] [--dry-run]

归档文件夹名 = 该任务的名称（--task-name 指定，默认 oc养成计划）。
映射表在 CATEGORY_MAP 中定义，键为子文件夹名，值为文件名前缀模式（按 glob）。
新项目按实际分类修改 CATEGORY_MAP，并用 --task-name 传入任务名即可。
"""

import argparse
import glob
import os
import shutil
import sys

CATEGORY_MAP = {
    "01_特征1_发型": ["feature1-*"],
    "02_特征2_眼睛": ["feature2-*"],
    "03_特征3_服装": ["feature3-*"],
    "04_特征4_武器": ["feature4-*"],
    "05_最终合成_四特征": ["final-portrait-*"],
    "06_最终合成_三特征": ["final-f123-*"],
    "07_人物设定图": ["人物设定图.png"],
    "08_血红氛围立绘": ["red-h-*", "red-v-*", "横版立绘初稿.png", "竖版立绘初稿.png"],
}

IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif")


def main():
    parser = argparse.ArgumentParser(description="按分类归档项目根目录图片")
    parser.add_argument("base", help="项目根目录绝对路径")
    parser.add_argument("--task-name", default="oc养成计划", help="归档文件夹名，即该任务的名称（默认 oc养成计划）")
    parser.add_argument("--dry-run", action="store_true", help="只预览不移动")
    args = parser.parse_args()

    base = os.path.abspath(args.base)
    if not os.path.isdir(base):
        sys.exit(f"目录不存在: {base}")

    total = 0
    for folder, patterns in CATEGORY_MAP.items():
        dest = os.path.join(base, args.task_name, folder)
        moved = []
        for pat in patterns:
            for path in glob.glob(os.path.join(base, pat)):
                if os.path.isfile(path) and path.lower().endswith(IMAGE_EXTS):
                    if not args.dry_run:
                        os.makedirs(dest, exist_ok=True)
                        shutil.move(path, os.path.join(dest, os.path.basename(path)))
                    moved.append(os.path.basename(path))
        total += len(moved)
        print(f"{folder}: {len(moved)}")
        for name in sorted(moved):
            print(f"  {name}")

    remaining = [
        f for f in os.listdir(base)
        if f.lower().endswith(IMAGE_EXTS) and os.path.isfile(os.path.join(base, f))
    ]
    print(f"总计: {total}")
    print(f"根目录剩余图片: {len(remaining)}")
    for name in remaining:
        print(f"  未归类: {name}")


if __name__ == "__main__":
    main()
