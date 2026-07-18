"""Meme generation using the Pillow imaging library."""
import os
import random
import textwrap

from PIL import Image, ImageDraw, ImageFont

FONT_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "fonts",
    "LiberationSans-Bold.ttf",
)


class MemeEngine:
    """Create memes by overlaying a quote onto a resized image.

    The engine loads an image from disk, resizes it to a maximum width
    while preserving the aspect ratio, draws a caption at a random
    location, and saves the result to the configured output directory.
    """

    def __init__(self, output_dir):
        """Store the output directory, creating it if necessary.

        Args:
            output_dir (str): Directory where generated memes are saved.
        """
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def make_meme(self, img_path, text, author, width=500) -> str:
        """Generate a captioned meme and return the saved image path.

        Args:
            img_path (str): Path to the source image (JPEG/PNG).
            text (str): The quote body to overlay.
            author (str): The quote author to overlay.
            width (int): Maximum output width in pixels (default 500).

        Returns:
            str: The file path of the generated meme image.

        Raises:
            FileNotFoundError: If the source image does not exist.
            OSError: If the image cannot be opened by Pillow.
        """
        image = self._load_and_resize(img_path, width)
        if text:
            self._draw_caption(image, text, author)
        return self._save(image)

    @staticmethod
    def _load_and_resize(img_path, width):
        """Open an image and resize it to ``width`` keeping aspect ratio."""
        if not os.path.exists(img_path):
            raise FileNotFoundError(f"Image not found: {img_path}")
        image = Image.open(img_path)
        if image.mode != "RGB":
            image = image.convert("RGB")
        max_width = min(width, 500)
        if image.width > max_width:
            ratio = max_width / float(image.width)
            new_height = int(image.height * ratio)
            image = image.resize((max_width, new_height))
        return image

    @staticmethod
    def _draw_caption(image, text, author):
        """Draw the wrapped quote and author at a random position."""
        draw = ImageDraw.Draw(image)
        font_size = 24
        font = ImageFont.truetype(FONT_PATH, font_size)
        author_font = ImageFont.truetype(FONT_PATH, font_size - 6)

        wrapped = textwrap.fill(text, width=max(10, image.width // 14))
        lines = wrapped.split("\n")
        author_line = f"- {author}"
        line_height = font_size + 6

        # Measure the widest line so the whole block stays on the canvas.
        block_width = max(
            MemeEngine._text_width(draw, line, font) for line in lines
        )
        block_width = max(block_width,
                          MemeEngine._text_width(draw, author_line,
                                                 author_font))
        block_height = line_height * (len(lines) + 1)

        max_x = max(10, image.width - block_width - 10)
        max_y = max(10, image.height - block_height - 10)
        start_x = random.randint(10, int(max_x))
        start_y = random.randint(10, int(max_y))

        current_y = start_y
        for line in lines:
            MemeEngine._draw_outlined_text(draw, (start_x, current_y),
                                           line, font)
            current_y += line_height
        MemeEngine._draw_outlined_text(draw, (start_x + 20, current_y),
                                       author_line, author_font)

    @staticmethod
    def _text_width(draw, text, font):
        """Return the pixel width of ``text`` rendered in ``font``."""
        left, _, right, _ = draw.textbbox((0, 0), text, font=font)
        return right - left

    @staticmethod
    def _draw_outlined_text(draw, position, text, font):
        """Draw white text with a black outline for readability."""
        x, y = position
        for dx in (-2, 2):
            for dy in (-2, 2):
                draw.text((x + dx, y + dy), text, font=font, fill=(0, 0, 0))
        draw.text((x, y), text, font=font, fill=(255, 255, 255))

    def _save(self, image):
        """Save the image with a random filename and return its path."""
        filename = f"meme_{random.randint(0, 1_000_000_000)}.png"
        out_path = os.path.join(self.output_dir, filename)
        image.save(out_path)
        return out_path
