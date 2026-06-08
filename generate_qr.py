#!/usr/bin/env python3
"""
生成节拍器二维码
修改下面的 URL 为你的 GitHub Pages 地址后运行：python generate_qr.py
"""

import qrcode
from PIL import Image

# ============================================================
# 修改这里：填入你的实际 GitHub Pages 地址
# 格式：https://你的用户名.github.io/metronome/
# ============================================================
URL = "https://zhaojy0215.github.io/metronome-h5/"
# ============================================================

OUTPUT_FILE = "metronome_qr.png"


def create_qr(url, output=OUTPUT_FILE):
    qr = qrcode.QRCode(
        version=3,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=12,
        border=2,
    )
    qr.add_data(url)
    qr.make(fit=True)

    # 生成基础二维码
    img = qr.make_image(fill_color="#1a1a2e", back_color="#f0f0f5")
    img = img.convert("RGB")

    # 可选：中间添加节拍器图标或文字
    from PIL import ImageDraw, ImageFont
    try:
        draw = ImageDraw.Draw(img)
        # 尝试加载字体，如果没有则使用默认
        try:
            font = ImageFont.truetype("arial.ttf", 40)
        except:
            font = ImageFont.load_default()

        # 在中间画一个圆形背景
        center_x, center_y = img.size[0] // 2, img.size[1] // 2
        radius = 45
        draw.ellipse(
            [center_x - radius, center_y - radius,
             center_x + radius, center_y + radius],
            fill="#e94560"
        )

        # 居中写 "♪"
        bbox = draw.textbbox((0, 0), "♪", font=font)
        text_w = bbox[2] - bbox[0]
        text_h = bbox[3] - bbox[1]
        draw.text(
            (center_x - text_w // 2, center_y - text_h // 2 - 5),
            "♪",
            fill="white",
            font=font
        )
    except Exception as e:
        print(f"装饰二维码时出错（不影响使用）: {e}")

    img.save(output)
    print(f"二维码已生成: {output}")
    print(f"指向地址: {url}")
    print(f"尺寸: {img.size[0]} x {img.size[1]} 像素")


if __name__ == "__main__":
    if "你的用户名" in URL:
        print("⚠️  请先编辑本文件，将 URL 中的 '你的用户名' 替换为你的 GitHub 用户名！")
        print(f"   当前 URL: {URL}")
    else:
        create_qr(URL)
