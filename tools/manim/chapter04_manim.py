"""M01: fixed orthographic view matching Figure 4.3; author-render candidate."""
import numpy as np
from manim import *
from smooth_arrows import BACKGROUND, planar_arrow

AZ, EL = np.deg2rad([-28, 15])
RIGHT_VIEW = np.array([-np.sin(AZ), np.cos(AZ), 0])
UP_VIEW = np.array([-np.sin(EL)*np.cos(AZ), -np.sin(EL)*np.sin(AZ), np.cos(EL)])
BLUE, ORANGE, GREEN, GRAY = '#75b8ff', '#ffab70', '#77d9a4', '#b7c2cc'


def position(t):
    return np.array([1.5+1.7*t, .8+2.8*t, 2.6+2.4*t-1.6*t*t])


def velocity(t):
    return np.array([1.7, 2.8, 2.4-3.2*t])


def average_velocity(h):
    return np.array([1.7, 2.8, 2.4-1.6*h])


def project(p):
    return np.array([RIGHT_VIEW@p, UP_VIEW@p, 0.])


def point(p):
    return 1.12*project(p)+np.array([-5.9,-2.05,0.])


class DisplacementToTangent(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND
        h = ValueTracker(1.)
        origin, base = point(np.zeros(3)), point(position(0))
        endpoint = lambda: point(position(h.get_value()))
        axes = VGroup()
        for p, name, offset in [(np.array([4.3,0,0]),'x',DOWN), (np.array([0,4.5,0]),'y',RIGHT), (np.array([0,0,4.1]),'z',UP)]:
            end = point(p)
            axes.add(planar_arrow(origin,end,GRAY,stroke_width=2), MathTex(name,font_size=30,color=GRAY).move_to(end+.24*offset))
        curve = VMobject(color=GRAY,stroke_width=3).set_points_as_corners([point(position(t)) for t in np.linspace(-.12,1.2,180)])
        r1 = planar_arrow(origin,base,BLUE)
        r2 = always_redraw(lambda: planar_arrow(origin,endpoint(),BLUE,stroke_width=2))
        chord = always_redraw(lambda: planar_arrow(base,endpoint(),ORANGE,head_length=.18,head_radius=.075))
        p1 = Dot(base,radius=.075,color=WHITE)
        p2 = Dot(endpoint(),radius=.065,color=ORANGE)
        p2.add_updater(lambda m:m.move_to(endpoint()))
        tangent = planar_arrow(base,point(position(0)+.57*velocity(0)),GREEN)
        tangent_label = MathTex(r'\vec{\rm v}(t_1)',color=GREEN,font_size=30).next_to(point(position(0)+.57*velocity(0)),UP,buff=.16)
        labels = VGroup(MathTex('O',font_size=28).next_to(origin,DOWN,buff=.12),MathTex('P_1',font_size=28).next_to(base,LEFT,buff=.15),MathTex(r'\vec r(t_1)',color=BLUE,font_size=28).move_to(origin+.72*(base-origin)+LEFT*.55))
        # Explicit swatches associate the two transient symbols with their arrows.
        def legend_item(symbol, color, width):
            swatch = planar_arrow(np.zeros(3), RIGHT*.55, color, stroke_width=width, head_length=.13, head_radius=.055)
            return VGroup(swatch, MathTex(symbol,color=color,font_size=32)).arrange(RIGHT,buff=.14)
        legend = VGroup(legend_item(r'\vec r(t_2)',BLUE,2),legend_item(r'\Delta\vec r',ORANGE,4)).arrange(RIGHT,buff=.45).move_to([-3.35,3.45,0])
        number = DecimalNumber(1.,num_decimal_places=2,font_size=36)
        number.add_updater(lambda m:m.set_value(h.get_value()))
        interval = VGroup(MathTex(r'\Delta t=',font_size=36),number).arrange(RIGHT,buff=.12).move_to([3.55,2.1,0])
        formula = MathTex(r'\bar{\vec{\rm v}}=\frac{\Delta\vec r}{\Delta t}',font_size=38,color=ORANGE).move_to([3.55,1.05,0])
        # Separate common-origin velocity comparison: same scale for both velocities.
        anchor = np.array([2.15,-1.7,0.])
        avg = always_redraw(lambda: planar_arrow(anchor,anchor+.66*project(average_velocity(h.get_value())),ORANGE,stroke_width=4))
        instant = planar_arrow(anchor,anchor+.66*project(velocity(0)),GREEN,stroke_width=3)
        key = VGroup(MathTex(r'\bar{\vec{\rm v}}',color=ORANGE,font_size=30),MathTex(r'\vec{\rm v}(t_1)',color=GREEN,font_size=30)).arrange(RIGHT,buff=.5).move_to([3.55,-2.5,0])
        self.add(axes,curve,r1,r2,chord,p1,p2,labels,legend,interval,formula,avg,instant,key,tangent,tangent_label)
        self.wait(1)
        self.play(h.animate.set_value(.02),run_time=6,rate_func=linear)
        self.wait(1)
        for item in (chord,r2,p2,avg,number):
            item.clear_updaters()
        self.play(FadeOut(chord),FadeOut(r2),FadeOut(p2),FadeOut(avg),FadeOut(interval),FadeOut(legend),FadeOut(key[0]),Transform(formula,MathTex(r'\vec{\rm v}(t_1)=\lim_{\Delta t\to0}\frac{\Delta\vec r}{\Delta t}',font_size=34,color=GREEN).move_to([3.55,1.05,0])))
        self.wait(2)
