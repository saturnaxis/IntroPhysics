"""Dark Manim Cartesian construction; author render required."""
from manim import *
import numpy as np
from smooth_arrows import BACKGROUND, manim_palette, draw_arrow

AXES, TEXT, COMPONENTS, RESULTANT = manim_palette()

class CartesianComponents(ThreeDScene):
    def construct(self):
        self.camera.background_color = BACKGROUND
        self.set_camera_orientation(phi=68*DEGREES, theta=-48*DEGREES, zoom=1.0)
        axes = ThreeDAxes(x_range=[0,4.7,1], y_range=[0,3.7,1], z_range=[0,3.0,1], x_length=4.7, y_length=3.7, z_length=3.0, axis_config=dict(color=AXES, stroke_width=2, include_ticks=True))
        axes.scale(1.25)
        self.play(Create(axes), run_time=1.2)
        def label(tex, point, color=TEXT, size=40):
            obj = MathTex(tex, color=color, font_size=size).move_to(axes.c2p(*point))
            self.add_fixed_orientation_mobjects(obj)
            return obj
        for tex, point in [('x',(4.95,0,0)),('y',(0,3.95,0)),('z',(0,0,3.25))]:
            label(tex,point,AXES)
        origin = axes.c2p(0,0,0)
        basis = []
        for v,c,tex,point in zip(np.eye(3), COMPONENTS, [r'\hat i',r'\hat j',r'\hat k'], [(1.1,-.35,0),(-.35,1.1,0),(-.35,0,1.1)]):
            basis.append(draw_arrow(self, origin, axes.c2p(*v), c, duration=.85, thickness=.03125, head_length=.225, head_radius=.08))
            basis.append(label(tex,point,c))
        self.wait(1.2)
        self.play(*[FadeOut(obj) for obj in basis])
        points = [(0,0,0),(4,0,0),(4,3,0),(4,3,2)]
        terms = [r"4\hat i", r"3\hat j", r"2\hat k"]
        # Pre-typeset a fixed equation layout; reveal terms as arrows finish.
        equation = MathTex(r"\vec A", "=", terms[0], "+", terms[1], "+", terms[2], r",\quad A=\sqrt{29}", color=TEXT, font_size=44).move_to([0,-2.65,0])
        for index, color in zip((2,4,6), COMPONENTS):
            equation[index].set_color(color)
        equation[0].set_color(RESULTANT)
        self.add_fixed_in_frame_mobjects(equation)
        for part in equation:
            part.set_opacity(0)
        for index,(a,b,c,tex,offset) in enumerate(zip(points,points[1:],COMPONENTS,[r'4\hat i',r'3\hat j',r'2\hat k'],[(0,-.45,-.1),(.45,0,-.15),(.48,0,0)])):
            draw_arrow(self, axes.c2p(*a), axes.c2p(*b), c, duration=1.8, thickness=.04375, head_length=.315, head_radius=.112)
            label(tex,(np.array(a)+np.array(b))/2+offset,c)
            reveal = (2,) if index == 0 else (2*index+1,2*index+2)
            self.play(*[equation[j].animate.set_opacity(1) for j in reveal], run_time=.4)
            self.wait(.5)
        draw_arrow(self, origin, axes.c2p(*points[-1]), RESULTANT, duration=2, thickness=.05, head_length=.36, head_radius=.128)
        label(r'\vec A',(1.8,1.4,1.65),RESULTANT,44)
        self.play(*[equation[j].animate.set_opacity(1) for j in (0,1,7)], run_time=.5)
        # Horizontal projection: a guide, not an additional vector.
        projection = DashedLine(origin, axes.c2p(4,3,0), dash_length=.035, dashed_ratio=.35, color=AXES, stroke_width=2.5)
        self.play(Create(projection), run_time=.8)
        self.wait(.6)
        # Orbit the camera while preserving the fixed-frame equation.
        self.move_camera(phi=68*DEGREES, theta=-20*DEGREES, zoom=0.85, run_time=3, rate_func=smooth)
        self.wait(5)
