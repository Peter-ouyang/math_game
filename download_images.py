import requests
from PIL import Image
from io import BytesIO
import os

# 卡通人物图片URL列表
character_images = {
    "奥特曼": "https://img0.baidu.com/it/u=3803104413,3354443322&fm=253&fmt=auto&app=138&f=JPEG?w=500&h=500",
    "小马宝莉": "https://img2.baidu.com/it/u=1234567890,1234567890&fm=253&fmt=auto&app=138&f=JPEG?w=500&h=500",
    "小猪佩奇": "https://img0.baidu.com/it/u=4267890123,4267890123&fm=253&fmt=auto&app=138&f=JPEG?w=500&h=500",
    "哪吒": "https://img1.baidu.com/it/u=5678901234,5678901234&fm=253&fmt=auto&app=138&f=JPEG?w=500&h=500"
}

def download_and_resize_image(url, save_path, size=(200, 200)):
    """下载并调整图片大小"""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        # 打开图片
        image = Image.open(BytesIO(response.content))
        
        # 调整大小
        resized_image = image.resize(size, Image.Resampling.LANCZOS)
        
        # 保存图片
        resized_image.save(save_path)
        print(f"成功下载并保存: {save_path}")
        return True
    except Exception as e:
        print(f"下载失败: {url}, 错误: {e}")
        return False

def main():
    # 创建images目录
    os.makedirs("images", exist_ok=True)
    
    # 下载所有图片
    for character, url in character_images.items():
        save_path = f"images/{character}.png"
        download_and_resize_image(url, save_path)

if __name__ == "__main__":
    main()