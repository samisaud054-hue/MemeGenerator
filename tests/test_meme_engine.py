"""Unit tests for the MemeEngine package."""
import os
import sys
import tempfile
import unittest

from PIL import Image

SRC = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"
)
sys.path.insert(0, SRC)

from MemeEngine import MemeEngine  # noqa: E402

SAMPLE_IMG = os.path.join(SRC, "_data", "photos", "dog", "xander_1.jpg")


class TestMemeEngine(unittest.TestCase):
    """Tests for the MemeEngine image operations."""

    def setUp(self):
        """Create a temporary output directory for each test."""
        self.tmp = tempfile.mkdtemp()
        self.engine = MemeEngine(self.tmp)

    def test_output_dir_created(self):
        """The output directory is created on construction."""
        self.assertTrue(os.path.isdir(self.tmp))

    def test_make_meme_returns_existing_path(self):
        """make_meme returns a path to a file that exists."""
        path = self.engine.make_meme(SAMPLE_IMG, "Good boy", "Xander")
        self.assertTrue(os.path.exists(path))

    def test_width_capped_at_500(self):
        """The generated meme is never wider than 500 pixels."""
        path = self.engine.make_meme(SAMPLE_IMG, "Good boy", "Xander", width=800)
        with Image.open(path) as image:
            self.assertLessEqual(image.width, 500)

    def test_aspect_ratio_preserved(self):
        """Resizing preserves the source aspect ratio."""
        with Image.open(SAMPLE_IMG) as original:
            src_ratio = original.width / original.height
        path = self.engine.make_meme(SAMPLE_IMG, "Hi", "Xander", width=300)
        with Image.open(path) as image:
            out_ratio = image.width / image.height
        self.assertAlmostEqual(src_ratio, out_ratio, places=1)

    def test_missing_image_raises(self):
        """A missing source image raises FileNotFoundError."""
        with self.assertRaises(FileNotFoundError):
            self.engine.make_meme("nope.jpg", "Hi", "Xander")


if __name__ == "__main__":
    unittest.main()
