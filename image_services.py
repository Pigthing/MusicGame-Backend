import requests
from PIL import Image
import io
import base64


def convert_cover_to_pixels(image_url: str):

    response = requests.get(image_url)

    if response.status_code != 200:
        raise Exception("Could not download image")

    image = Image.open(
        io.BytesIO(response.content)
    )

    # Roblox UI size
    image = image.resize((256,256))

    # Needed for EditableImage
    image = image.convert("RGBA")

    pixels = image.tobytes()

    encoded = base64.b64encode(
        pixels
    ).decode()

    return {
        "width": 256,
        "height": 256,
        "pixels": encoded
    }
