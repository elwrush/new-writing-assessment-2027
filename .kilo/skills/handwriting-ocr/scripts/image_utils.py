"""Image utilities for the OCR pipeline."""

from pathlib import Path
from io import BytesIO
from typing import Tuple

from PIL import Image

MAX_WIDTH_DEFAULT = 1024


def resize_image(image_path: Path, max_width: int = MAX_WIDTH_DEFAULT) -> Image.Image:
    """Load and resize image if it exceeds max_width.
    
    Args:
        image_path: Path to the image file.
        max_width: Maximum width in pixels.
        
    Returns:
        PIL Image in RGB format.
    """
    with Image.open(image_path) as img:
        img = img.convert("RGB")
        w, h = img.size
        if w > max_width:
            new_height = int(h * max_width / w)
            img = img.resize((max_width, new_height), Image.LANCZOS)
        return img


def encode_image_to_base64(image: Image.Image, format: str = "JPEG", quality: int = 85) -> str:
    """Encode a PIL Image to base64 string.
    
    Args:
        image: PIL Image to encode.
        format: Output format (JPEG, PNG, etc.).
        quality: Compression quality (1-100).
        
    Returns:
        Base64-encoded string of the image.
    """
    buf = BytesIO()
    image.save(buf, format=format, quality=quality)
    return buf.getvalue()


def resize_and_encode(image_path: Path, max_width: int = MAX_WIDTH_DEFAULT) -> str:
    """Load, resize and encode an image to base64 JPEG.
    
    Args:
        image_path: Path to the image file.
        max_width: Maximum width in pixels.
        
    Returns:
        Base64-encoded JPEG string.
    """
    img = resize_image(image_path, max_width)
    return encode_image_to_base64(img, "JPEG", 85)


def get_image_info(image_path: Path) -> Tuple[int, int, str]:
    """Get basic information about an image.
    
    Args:
        image_path: Path to the image file.
        
    Returns:
        Tuple of (width, height, format).
    """
    with Image.open(image_path) as img:
        return img.size[0], img.size[1], img.format