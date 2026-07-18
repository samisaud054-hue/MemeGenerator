"""Meme Engine package.

Provides :class:`MemeEngine`, which loads an image, resizes it, overlays a
quote caption using Pillow, and saves the generated meme to disk.
"""
from .meme_engine import MemeEngine

__all__ = ["MemeEngine"]
