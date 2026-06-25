

from PIL import Image
import os
import time
import io
import win32clipboard

WATCH_FOLDER = r"C:\Users\ユーザー名\Pictures\Screenshots"

def copy_image_to_clipboard(image_path):
    img = Image.open(image_path)
    # クリップボード用BMPへ変換
    output = io.BytesIO()
    img.convert("RGB").save(
        output,
        "BMP"
    )
    data = output.getvalue()[14:]  # BMPヘッダ削除
    output.close()
    win32clipboard.OpenClipboard()
    win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardData(
        win32clipboard.CF_DIB,
        data
    )
    win32clipboard.CloseClipboard()

def convert_png_to_webp():

    for filename in os.listdir(WATCH_FOLDER):
        if filename.lower().endswith(".png"):
            png_path = os.path.join(
                WATCH_FOLDER,
                filename
            )
            webp_path = os.path.splitext(
                png_path
            )[0] + ".webp"
            # 既に変換済みならスキップ
            if os.path.exists(webp_path):
                continue
            try:
                img = Image.open(png_path)
                # WebP保存
                img.convert("RGB").save(
                    webp_path,
                    "WEBP",
                    quality=75
                )
                # サイズ比較
                png_size = os.path.getsize(
                    png_path
                )
                webp_size = os.path.getsize(
                    webp_path
                )
                if webp_size < png_size:
                    # WebPの方が小さい場合のみコピー
                    copy_image_to_clipboard(
                        webp_path
                    )
                    print(
                        f"{filename} → WebP変換 + クリップボードコピー"
                    )
                    print(
                        f"PNG:{png_size/1024:.1f}KB "
                        f"WebP:{webp_size/1024:.1f}KB"
                    )
                else:
                    # WebPの方が大きい場合
                    print(
                        f"{filename} → WebPが大きいためコピーなし"
                    )
                    print(
                        f"PNG:{png_size/1024:.1f}KB "
                        f"WebP:{webp_size/1024:.1f}KB"
                    )
            except Exception as e:
                print(e)

print("監視開始")

while True:
    convert_png_to_webp()
    time.sleep(2)