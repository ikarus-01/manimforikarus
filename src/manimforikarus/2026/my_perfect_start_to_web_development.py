from manim import *
from ikarus_assets import *

class ConceptsList(IkarusScene):
    def construct(self):
        base = Text("1", color = ikarus_gold, font_size = 96)
        base_shape = Square(side_length = 5.5, color = ikarus_gold, fill_color = ikarus_gold, fill_opacity = 0.3).rotate(45 * DEGREES)
        circle = Circle(radius = 3, color = ikarus_gold, fill_color = ikarus_gold, fill_opacity = 0.3)
        rectangle = Rectangle(height = 4, width = 10, color = ikarus_gold, fill_color = ikarus_gold, fill_opacity = 0.3)
        triangle = Triangle(radius = 5, color = ikarus_gold, fill_color = ikarus_gold, fill_opacity = 0.3).shift(DOWN)
        num2 = Text("2", color = ikarus_gold, font_size = 96)
        num3 = Text("3", color = ikarus_gold, font_size = 96)
        num4 = Text("4", color = ikarus_gold, font_size = 96)
        txt1 = Text("How to Learn", font_size = 64)
        txt2 = Text("Internet Basics", font_size = 64)
        txt3 = Text("Command Shell Basics", font_size = 64)
        txt4 = Text("Git Basics", font_size = 64)
        self.wait(3)
        self.play(Write(base), Create(base_shape ))
        self.play(Transform(base, txt1), Rotate(base_shape, 45 * DEGREES))
        self.wait(3)
        self.play(Transform(base, num2), Transform(base_shape, circle))
        self.play(Transform(base, txt2))
        self.wait(3)
        self.play(Transform(base, num3), Transform(base_shape, rectangle))
        self.play(Transform(base, txt3))
        self.wait(3) 
        self.play(Transform(base, num4), Transform(base_shape, triangle))
        self.play(Transform(base, txt4))
        self.wait(3)
 
class WebExplanation(IkarusScene):
    def construct(self):
        web_text = Text("Web", color = ikarus_gold, font_size = 96)
        web_shape = Square(side_length = 3, color = ikarus_gold, fill_color = ikarus_gold, fill_opacity = 0.3).rotate(45 * DEGREES)
        web_group = VGroup(web_text, web_shape)
        internet_text = Text("Internet", color = BLUE, font_size = 64)
        internet_shape = Circle(radius = 2, color = BLUE, fill_color = BLUE, fill_opacity = 0.3).rotate(45 * DEGREES)
        internet_container = Rectangle(width = 10, height = 4, color = BLUE, fill_color = BLUE, fill_opacity = 0.3)
        internet_explanation = Text("Actual hardware and infrastructure\n of wires and connections that we need \nto do everything on the web.", font_size = 36)
        internet_group = VGroup(internet_text, internet_shape).shift(RIGHT * 2)
        self.wait(3)
        self.play(Write(web_group))
        self.play(web_group.animate.shift(LEFT*3))
        self.play(Write(internet_group))
        self.wait(3)  
        ## 7 Seconds
        self.play(FadeOut(web_group, internet_text), Transform(internet_shape, internet_container))
        self.play(Write(internet_explanation, run_time = 5))
        self.wait(4)

        
    