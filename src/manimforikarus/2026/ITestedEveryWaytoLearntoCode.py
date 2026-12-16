from manim import *
ikarus_gold = ManimColor.from_rgb((239, 191, 4))
ikarus_purple = ManimColor.from_rgb((20, 2, 30))
class IkarusScene(Scene):
    """Base Scene for Ikarus w/ Purple BG"""
    def __init__(self, renderer = None, camera_class = Camera, always_update_mobjects = False, random_seed = None, skip_animations = False):
        super().__init__(renderer, camera_class, always_update_mobjects, random_seed, skip_animations)
        self.camera.background_color = ikarus_purple
class IntroExplanation(IkarusScene):
    def construct(self):
        txt1 = Text("It's very easy to get stuck in choosing how to learn.", font_size = 48)
        self.play(Write(txt1, run_time = 3))
        self.wait(3)
class WordsPerMinuteExplanation(IkarusScene):
    def construct(self):
        txt1 = Text("I realized an inherent limit to videos.", font_size = 64)
        txt2 = Text("Average Reading Speed:", font_size = 64).shift(UP, LEFT * 2)
        txt3 = Text("Average Talking Speed:", font_size = 64).shift(DOWN, LEFT * 2)
        txt4 = Text("240WPM", font_size = 64, color = ikarus_gold).next_to(txt2)
        txt5 = Text("140WPM", font_size = 64, color = ikarus_gold).next_to(txt3)
        self.wait(1)
        self.play(Write(txt1, run_time = 2))
        self.wait(1)
        self.play(FadeOut(txt1), Write(txt2), run_time = 1)
        self.wait(1)
        self.play(Write(txt4), run_time = 1)
        self.wait(2)
        self.play(Write(txt3), run_time = 1)
        self.wait(1)
        self.play(Write(txt5), run_time = 1)
        self.wait(1) 
class CompleteBeginnerExplanation(IkarusScene):
    def construct(self):
        txt1 = Text("If you're a complete beginner to coding,", font_size = 56).shift(UP)
        txt2 = Text("YouTube may still be useful to start off.", font_size = 56).next_to(txt1, DOWN)
        self.play(Write(txt1), run_time = 2)
        self.play(Write(txt2), run_time = 2)
        self.wait(1)
class BookExplanation(IkarusScene):
    def construct(self):
        txt1 = Text("Faster Paced", font_size = 96).shift(UP)
        txt2 = Text("More In-Depth", font_size = 96).shift(DOWN)
        txt3 = Text("Pointing out common pitfalls", font_size = 48).move_to(txt1)
        txt4 = Text("Talking about the history of Javscript", font_size = 48).move_to(txt2)
        self.wait(1)
        self.play(Write(txt1), run_time = 1)
        self.wait(1)
        self.play(Write(txt2), run_time = 1)
        self.play(Transform(txt1, txt3), run_time = 1)
        self.wait(1)
        self.play(Transform(txt2, txt4), run_time = 1)
        self.wait(2) 
class SubscriptionIntervention(IkarusScene):
    def construct(self):
        txt1 = Text("If you like coding and learning to code,", font_size = 56).shift(UP)
        txt2 = Text("Subscribe!", font_size = 96).next_to(txt1, DOWN)
        self.wait(1)
        self.play(Write(txt1, run_time = 2))
        self.play(Write(txt2, run_time = 1))
        self.wait(1)
class CodecademyExercises(IkarusScene):
    def construct(self):
        txt1 = Text("Concept -> Exercise", font_size = 64).shift(UP)
        txt2 = txt1.copy().shift(DOWN)
        txt3 = txt2.copy().shift(DOWN)
        g1 = VGroup(txt1, txt2, txt3)
        txt4 = Text("These exercises were just copying and pasting what you just learned.", font_size = 36)
        txt5 = Text("They never truly challenged me.", font_size = 64)
        self.wait(1)
        self.play(Write(txt1, run_time = 1))
        self.play(Write(txt2, run_time = 1))
        self.play(Write(txt3, run_time = 1))
        self.wait(2)
        self.play(Unwrite(g1, run_time = 2))
        self.play(Write(txt4, run_time = 3))
        self.wait(1)
        self.play(Transform(txt4, txt5, run_time = 1))
        self.wait(1)
class OdinProjectCategories(IkarusScene):
    def construct(self):
        txt1 = Text("The categories were also well-organized,").shift(UP)
        txt2 = Text("so I could skip around to desired concepts freely.").next_to(txt1, DOWN)
        self.play(Write(txt1, run_time = 1))
        self.wait(1)
        self.play(Write(txt2, run_time = 3))
        self.wait(1)