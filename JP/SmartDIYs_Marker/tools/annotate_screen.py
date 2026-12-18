#!/usr/bin/env python3
"""メイン画面の画像に番号の枠を書き込む (3_screen.md「メイン画面」用)。

使い方: python3 tools/annotate_screen.py <撮った画像> images/screen_main.png
枠の位置は MARKER_WINDOW_SIZE=1280x800 で撮った画面に合わせた論理座標。画面の配置が変わったら AREAS を直す。
"""
import sys

from PIL import Image, ImageDraw, ImageFont

# (番号, 左, 上, 右, 下[, 丸の中心 x, y])。丸は既定で枠の右上の角
AREAS = [
    (1, 2, 2, 345, 49, 368, 25),          # 加工機
    (2, 665, 4, 815, 48, 740, 66),        # 加工回数・推定時間
    (3, 825, 4, 1274, 48, 1050, 66),       # 加工のボタン
    (4, 2, 52, 672, 88, 692, 70),         # ツールバー
    (5, 2, 92, 38, 466, 20, 482),  # ツール
    (6, 40, 90, 775, 772, 752, 112),       # キャンバス
    (7, 780, 92, 1024, 260, 1004, 210),     # オブジェクトリスト
    (8, 780, 262, 1024, 382, 1004, 282),    # 変形
    (9, 780, 386, 1024, 492, 1004, 406),    # 加工
    (10, 1028, 92, 1274, 322, 1252, 200),   # レイヤー管理
    (11, 1028, 326, 1274, 730, 1252, 346),  # パラメータ
    (12, 0, 778, 1280, 800, 640, 789),  # ステータスバー
]

COLOR = (255, 140, 0)


def main(src: str, dst: str) -> None:
    image = Image.open(src).convert("RGB")
    scale = image.width / 1280
    draw = ImageDraw.Draw(image)
    radius = int(15 * scale)
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", int(18 * scale))
    except OSError:
        font = ImageFont.load_default()
    for number, left, top, right, bottom, *center in AREAS:
        box = [int(v * scale) for v in (left, top, right, bottom)]
        draw.rectangle(box, outline=COLOR, width=max(2, int(2 * scale)))
        cx, cy = (int(v * scale) for v in center) if center else (box[2], box[1])
        cx = min(max(cx, radius), image.width - radius)
        cy = min(max(cy, radius), image.height - radius)
        draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=COLOR)
        draw.text((cx, cy), str(number), fill="white", font=font, anchor="mm")
    image.save(dst, optimize=True)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
