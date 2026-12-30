"""M03 candidate: uniform circular motion, independent of accepted M01."""
import numpy as np
from manim import *
from smooth_arrows import BACKGROUND, planar_arrow

BLUE, GREEN, PURPLE, GRAY = '#75b8ff', '#77d9a4', '#d6a0ff', '#b7c2cc'
R, OMEGA = 2.2, 2*np.pi/8
CENTER = np.array([-2.65, 0., 0.])

def state(t):
    theta = np.pi/4 + OMEGA*t
    radial = np.array([np.cos(theta), np.sin(theta), 0.])
    tangent = np.array([-np.sin(theta), np.cos(theta), 0.])
    return R*radial, R*OMEGA*tangent, -R*OMEGA**2*radial

class UniformCircularMotion(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND
        clock = ValueTracker(0.)
        def geometry():
            r, v, a = state(clock.get_value())
            particle = CENTER+r
            return CENTER, particle, particle+.85*v, particle+.85*a
        c, x, y, z = geometry()
        orbit = DashedVMobject(Circle(radius=R,color=GRAY,stroke_width=2).move_to(CENTER),num_dashes=60)
        # Inward acceleration overlays the outer portion of the radius.
        # Offset the radius label and use a fixed legend rather than moving text.
        radius = planar_arrow(c,x,BLUE,stroke_width=3)
        vel = planar_arrow(x,y,GREEN)
        acc = planar_arrow(x,z,PURPLE)
        def update_arrow(m, i, j, color, width):
            points = geometry()
            m.become(planar_arrow(points[i],points[j],color,stroke_width=width))
        radius.add_updater(lambda m: update_arrow(m,0,1,BLUE,3))
        vel.add_updater(lambda m: update_arrow(m,1,2,GREEN,4))
        acc.add_updater(lambda m: update_arrow(m,1,3,PURPLE,4))
        dot = Dot(x,radius=.09,color=WHITE)
        dot.add_updater(lambda m:m.move_to(geometry()[1]))
        origin = Dot(CENTER,radius=.06,color=WHITE)
        def key(symbol, description, color):
            swatch = planar_arrow(np.zeros(3),RIGHT*.55,color,head_length=.14,head_radius=.06)
            return VGroup(swatch,MathTex(symbol,color=color,font_size=38),Text(description,font_size=25,color=GRAY)).arrange(RIGHT,buff=.17)
        legend = VGroup(key(r'\vec r','Position',BLUE),key(r'\vec{\rm v}','Velocity',GREEN),key(r'\vec a_c','Acceleration',PURPLE)).arrange(DOWN,aligned_edge=LEFT,buff=.38).move_to([3.3,1.55,0])
        equations = VGroup(MathTex(r'{\rm v}=r\omega=\mathrm{constant}',color=GREEN,font_size=36),MathTex(r'a_c=\frac{{\rm v}^2}{r}',color=PURPLE,font_size=38),MathTex(r'\vec{\rm v}\perp\vec a_c',font_size=36)).arrange(DOWN,buff=.42).move_to([3.3,-1.2,0])
        self.add(orbit,radius,acc,vel,origin,dot,legend,equations)
        self.wait(1)
        self.play(clock.animate.set_value(8),run_time=8,rate_func=linear)
        self.wait(2)
