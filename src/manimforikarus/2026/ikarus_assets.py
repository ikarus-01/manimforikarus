from manim import *
ikarus_gold = ManimColor.from_rgb((239, 191, 4))
ikarus_purple = ManimColor.from_rgb((20, 2, 30))
class IkarusScene(Scene):
    """Base Scene for Ikarus w/ Purple BG"""
    def __init__(self, renderer = None, camera_class = Camera, always_update_mobjects = False, random_seed = None, skip_animations = False):
        super().__init__(renderer, camera_class, always_update_mobjects, random_seed, skip_animations)
        self.camera.background_color = ikarus_purple