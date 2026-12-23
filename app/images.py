from dotenv import load_dotenv
from imagekitio import ImageKit
import os

load_dotenv()

url_endpoint = os.getenv("IMAGEKIT_URL")
imagekit = ImageKit(private_key=os.getenv("IMAGEKIT_PRIVATE_KEY"))


def build_image_url(src: str) -> str:
    if not url_endpoint:
        raise RuntimeError("IMAGEKIT_URL is not configured")
    return imagekit.helper.build_url(url_endpoint=url_endpoint, src=src)
