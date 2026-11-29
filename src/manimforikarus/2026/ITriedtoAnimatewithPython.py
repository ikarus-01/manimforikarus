## Manimations for ikarus's video I Tried to Animate with Python
from manim import *
from manim.camera.camera import Camera
from manim.camera.multi_camera import MultiCamera
from manim.constants import DEFAULT_MOBJECT_TO_EDGE_BUFFER, ORIGIN, RIGHT, UP
ikarus_gold = ManimColor.from_rgb((239, 191, 4))
ikarus_purple = ManimColor.from_rgb((20, 2, 30))
class IkarusScene(Scene):
    """Base Scene for Ikarus w/ Purple BG"""
    def __init__(self, renderer = None, camera_class = Camera, always_update_mobjects = False, random_seed = None, skip_animations = False):
        super().__init__(renderer, camera_class, always_update_mobjects, random_seed, skip_animations)
        self.camera.background_color = ikarus_purple
class ExplainingManim(IkarusScene):
    """Explains basic information about Manim"""
    def construct(self):
        ban = ManimBanner()
        txt1 = Text("This is Manim.", font_size = 128).next_to(ban, DOWN)
        txt2 = Text("Mathematical Animation", font_size = 96).move_to([0, 2.5, 0])
        img1 = ImageMobject("python_logo").scale(1.75).move_to([-3.5, -0.5, 0])
        txt3 = Text("Python Library", font_size = 64).next_to(img1, DOWN)
        tri = Triangle(color = ikarus_gold, fill_color = ikarus_gold, fill_opacity = 1).move_to([3.5, -0.5, 0])
        cir = Circle(color = ikarus_gold, fill_color = ikarus_gold, fill_opacity = 1).scale(2).move_to(tri)
        sqr = Square(color = BLUE, fill_color = BLUE, fill_opacity = 1).move_to(cir).rotate(45 * DEGREES)
        txt4 = Text("Smooth, Sleek, Professional", font_size=72)
        txt5 = Text("0", font_size=128).move_to([-5, 2.5, 0])
        arr1 = Arrow(start = [-5, 1.5, 0], end = [-5, -3, 0])
        rct1 = Rectangle(fill_color = ikarus_gold, fill_opacity = 1, height = 1.25, width = 10).next_to(txt5).shift(UP * 0.4, RIGHT * 0.5)
        rct2 = Rectangle(fill_color = ikarus_gold, fill_opacity = 1, height = 1.25, width = 10).next_to(rct1, DOWN)
        rct3 = Rectangle(fill_color = ikarus_gold, fill_opacity = 1, height = 1.25, width = 10).next_to(rct2, DOWN)
        rct4 = Rectangle(fill_color = ikarus_gold, fill_opacity = 1, height = 1.25, width = 10).next_to(rct3, DOWN)
        rct5 = Rectangle(fill_color = ikarus_gold, fill_opacity = 1, height = 1.25, width = 10).next_to(rct4, DOWN)
        rctgroup1 = VGroup(rct1, rct2, rct3, rct4, rct5)
        img2 = ImageMobject("mandelbrot_set").scale(0.7)
        txt6 = Text("The Mandelbrot Set", font_size=96).next_to(img2, DOWN)
        self.play(Write(ban))
        self.play(Write(txt1))
        self.wait(3)
        self.play(FadeOut(ban))
        self.play(Transform(txt1, txt2))
        self.wait(3)
        self.play(Write(txt3))
        self.wait(3)
        self.play(FadeIn(img1))
        self.wait(3)
        self.play(Create(tri))
        self.play(Transform(tri, cir))
        self.play(Transform(tri, sqr))
        self.play(Rotate(tri, 720 * DEGREES, run_time = 4))
        self.wait(3)
        self.play(FadeOut(tri, img1, txt1, txt3))
        self.play(Write(txt4, run_time = 2))
        self.wait(3)
        self.play(Unwrite(txt4), Write(txt5))
        self.play(Create(arr1))
        self.wait(3)
        self.play(Create(rctgroup1, run_time = 2))
        self.wait(3)
        self.play(Uncreate(txt5), Uncreate(arr1))
        self.play(Uncreate(rctgroup1, run_time = 2))
        self.wait(3)
        self.play(FadeIn(img2), Write(txt6))
        self.wait(3)
class InstallingThings(IkarusScene):
    """Showcases a few things required to setup Manim"""
    def construct(self):
        img1 = ImageMobject("Homebrew_logo")
        tex1 = Tex(r"\LaTeX", font_size=192)
        tex2 = Tex(r"$\sum_{k=1}^{n}k^2=\frac{n(n+1)(2n+1)}{6}$", font_size = 128)
        img2 = ImageMobject("package").scale(0.75).shift(UP)
        txt1 = Text("Cairo", font_size=192).next_to(img2, DOWN)
        self.play(FadeIn(img1))
        self.wait(3)
        self.play(FadeOut(img1))
        self.play(Write(tex1))
        self.wait(3)
        self.play(tex1.animate.shift(UP * 2))
        self.play(Write(tex2))
        self.wait(3)
        self.play(FadeOut(tex1, tex2),FadeIn(img2), Write(txt1))
        self.wait(8)
class ExplainingManimSpecifics(IkarusScene):
    """Explains the Scene class, construct method, and Mobjects"""
    def construct(self):
        txt1 = Text("Scene", font_size = 128).shift(LEFT * 3, UP * 3)
        txt2 = Text("Construct", font_size = 128).next_to(txt1, DOWN).shift(DOWN * 1.25)
        txt3 = Text("Mobject", font_size = 128).next_to(txt1, DOWN).shift(DOWN * 4)
        rct1 = Rectangle(color = ikarus_gold, fill_color = ikarus_gold, fill_opacity = 0.6).next_to(txt1).shift(DOWN * 0.25, RIGHT * 2)
        tri1 = Triangle(color = ikarus_gold, fill_color = ikarus_gold, fill_opacity = 0.6).next_to(txt2).shift(RIGHT)
        cir1 = Circle(color = ikarus_gold, fill_color = ikarus_gold, fill_opacity = 0.6).next_to(tri1, DOWN).shift(DOWN)
        self.play(Write(txt1))
        self.play(Create(rct1))
        self.wait(3)
        self.play(Write(txt2))
        self.play(Transform(rct1, tri1))
        self.wait(3)
        self.play(Write(txt3))
        self.play(Transform(rct1, cir1))
        self.wait(3)
        self.play(rct1.animate.shift(UP * 5.5))
        self.play(rct1.animate.shift(DOWN * 5.5))
        self.wait(3)
class ExplainingDataSets(IkarusScene):
    """Explains the utility of Manim in data visualization"""
    def construct(self):
        txt1 = Text("Data Sets in Manim", font_size = 96).shift(UP * 3)
        tex1 = Tex(r"$y=2x+1$", font_size = 96).shift(LEFT * 4)
        ax1 = Axes(x_range=[0, 3], y_range=[0, 8], x_length= 8, y_length = 6).next_to(tex1).shift(DOWN * 0.75)
        gra1 = ax1.plot(lambda x : 2 * x + 1, [0, 3])
        rct1 = Rectangle(fill_color = ikarus_gold, color = ikarus_gold, fill_opacity = 0.6, height = 6, width = 2).next_to(txt1, DOWN).shift(LEFT * 4)
        cir1 = Circle(fill_color = ikarus_gold, color = ikarus_gold, fill_opacity = 0.6, radius = 2)
        ax2 = Axes([-2, 2], [-2, 2], x_length = 4, y_length = 4).next_to(cir1)
        self.play(Write(txt1))
        self.wait(3)
        self.play(Write(tex1), Create(ax1), Create(gra1))
        self.wait(3)
        self.play(Unwrite(tex1), Uncreate(ax1), Uncreate(gra1))
        self.play(Create(rct1))
        self.play(Create(cir1))
        self.play(Create(ax2))
        self.wait(3)
class ExplainingTheMandelbrotSet(IkarusScene):
    """Explains the Mandelbrot Set"""
    def construct(self):
        txt1 = Text("The Mandelbrot Set", font_size = 96).shift(UP * 3)
        tex1 = Tex(r"$5+3i$", font_size = 128).shift(LEFT * 4)
        cp1 = ComplexPlane(x_range = [-6, 6], y_range = [-6, 6], x_length = 6, y_length = 6).next_to(tex1).shift(RIGHT * 2, DOWN * 0.75)
        p1 = cp1.number_to_point(complex(5, 3))
        d1 = Dot(p1, color = ikarus_gold)
        l1 = cp1.get_vertical_line(p1, stroke_width = 5)
        l2 = cp1.get_horizontal_line(p1, stroke_width = 5)
        tex2 = Tex(r"$f(z)=z^2+c$", font_size = 128)
        cp2 = ComplexPlane(x_range = [-2, 2], y_range = [-2, 2], x_length = 4, y_length = 4)
        cir1 = Circle(radius = 2, color = ikarus_gold)
        num1 = complex(0, 1)
        p2 = cp2.number_to_point(num1)
        d2 = Dot(p2)
        self.play(Write(txt1))
        self.wait(3)
        self.play(Create(cp1))
        self.wait(3)
        self.play(Write(tex1), Create(d1))
        self.wait(3)
        self.play(Create(l1))
        self.wait(3)
        self.play(Create(l2))
        self.wait(3)
        self.play(Uncreate(l1), Uncreate(l2), Uncreate(d1), Uncreate(cp1), Unwrite(tex1))
        self.wait(3)
        self.play(Write(tex2))
        self.wait(3)
        self.play(Unwrite(tex2))
        self.play(Create(cp2), Create(cir1))
        self.wait(3)
        self.play(Create(d2))
        for n in range(0, 5):
            num1 = num1 * num1 + num1
            self.play(Transform(d2, Dot(cp2.number_to_point(num1))))
        self.wait(3)
class ZoomScaling(IkarusScene):
    """Explains how the zoom and resolution of the Mandelbrot Set will proportionally scale"""
    def construct(self):
        txt1 = Text("Zoom", font_size = 96).shift(LEFT * 4, UP * 2)
        txt2 = Text("Resolution", font_size = 96).shift(RIGHT * 3, UP * 2)
        txt3 = Text("0x", font_size = 128).next_to(txt1, DOWN)
        txt4 = Text.copy(txt3).next_to(txt2, DOWN)
        self.play(Write(txt1), Write(txt2))
        self.wait(3)
        self.play(Write(txt3), Write(txt4))
        self.play(Transform(txt3, Text("2x", font_size = 128).next_to(txt1, DOWN)), Transform(txt4, Text("2x", font_size = 128).next_to(txt2, DOWN)))
        self.play(Transform(txt3, Text("4x", font_size = 128).next_to(txt1, DOWN)), Transform(txt4, Text("4x", font_size = 128).next_to(txt2, DOWN)))
        self.play(Transform(txt3, Text("8x", font_size = 128).next_to(txt1, DOWN)), Transform(txt4, Text("8x", font_size = 128).next_to(txt2, DOWN)))
        self.play(Transform(txt3, Text("16x", font_size = 128).next_to(txt1, DOWN)), Transform(txt4, Text("16x", font_size = 128).next_to(txt2, DOWN)))
        self.wait(3)
class ExplainingUV(IkarusScene):
    """Explains the Python package manager UV"""
    def construct(self):
        img1 = ImageMobject("uv_logo").scale(1.25).shift(UP)
        txt1 = Text("Python Project Manager", font_size = 96).next_to(img1, DOWN).shift(DOWN)
        self.play(FadeIn(img1))
        self.wait(3)
        self.play(Write(txt1))
        self.wait(3)
class ExplainingManimSideview(IkarusScene):
    """Explains the extension Manim Sideview"""
    def construct(self):
        img1 = ImageMobject("manim_sideview_logo").scale(0.3).shift(UP)
        txt1 = Text("Manim Sideview", font_size = 128).next_to(img1, DOWN)
        self.play(FadeIn(img1), Write(txt1))
        self.wait(3)
class ExplainingMandelbrotMethod(IkarusScene):
    """Explains how the Mandelbrot Set was estimated with a method"""
    def construct(self):
        txt1 = Text("Is c in the Mandelbrot Set?", font_size = 72).shift(UP * 3)
        tbl1 = MobjectTable([[Tex(r"$0$"), Tex(r"$c$")], [Tex(r"$1$"), Tex(r"$f(c)$")], [Tex(r"$2$"), Tex(r"$f^2(c)$")], [Tex(r"$3$"), Tex(r"$f^3(c)$")], [Tex(r"$4$"), Tex(r"$f^4(c)$")]]).shift(DOWN)
        tex1 = Tex(r"$f^n(x) > 2\Rightarrow n$", font_size = 128).shift(UP)
        txt2 = Text("else return iterations", font_size = 96).next_to(tex1, DOWN)
        self.play(Write(txt1))
        self.wait(3)
        self.play(tbl1.create(run_time = 3))
        self.wait(3)
        self.play(FadeOut(tbl1), Write(tex1))
        self.wait(3)
        self.play(Write(txt2))
        self.wait(3)
class ExplainingZoomedScene(ZoomedScene):
    """Explains the Zoomed Scene's function"""
    def __init__(self, camera_class = MultiCamera, zoomed_display_height = 3, zoomed_display_width = 3, zoomed_display_center = None, zoomed_display_corner = UP + RIGHT, zoomed_display_corner_buff = DEFAULT_MOBJECT_TO_EDGE_BUFFER, zoomed_camera_config = { "default_frame_stroke_width": 2,"background_opacity": 1 }, zoomed_camera_image_mobject_config = {}, zoomed_camera_frame_starting_position = ORIGIN, zoom_factor = 0.15, image_frame_stroke_width = 3, zoom_activated = False, **kwargs):
        super().__init__(camera_class, zoomed_display_height, zoomed_display_width, zoomed_display_center, zoomed_display_corner, zoomed_display_corner_buff, zoomed_camera_config, zoomed_camera_image_mobject_config, zoomed_camera_frame_starting_position, zoom_factor, image_frame_stroke_width, zoom_activated, **kwargs)
        self.zoom_factor = 0.5
    def construct(self):
        self.camera.background_color = ikarus_purple
        txt1 = Text("Zoomed Scene", font_size = 128)
        self.play(Write(txt1))
        self.wait(3)
        self.activate_zooming(False)
        self.play(self.zoomed_camera.frame.animate.shift(LEFT * 2))
        self.play(self.zoomed_camera.frame.animate.shift(RIGHT * 2))
        self.wait(3)
