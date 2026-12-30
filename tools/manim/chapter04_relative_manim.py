"""M04: one projectile, two translating inertial reference frames."""
import numpy as np
from manim import *
from smooth_arrows import BACKGROUND, planar_arrow

BLUE, GREEN, PURPLE, GRAY = '#75b8ff', '#77d9a4', '#d6a0ff', '#b7c2cc'
G, U, VY = 9.8, 4., 9.8
T = 2*VY/G
SCALE = .48
ORIGINS = np.array([[-5.7,-1.1,0.],[1.4,-1.1,0.]])

def state(t):
    y = VY*t-.5*G*t*t
    return np.array([U*t,y,0.]), np.array([0.,y,0.]), np.array([U,VY-G*t,0.]), np.array([0.,VY-G*t,0.]), np.array([0.,-G,0.])

class RelativeReferenceFrames(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND
        clock = ValueTracker(0.)
        self.add(Line([0,-2.5,0],[0,3.25,0],color=GRAY,stroke_opacity=.35))
        for i, title in enumerate(['Ground frame','Cart frame']):
            o = ORIGINS[i]
            self.add(Text(title,font_size=34).move_to([(-3.5,3.5)[i],3.35,0]))
            self.add(MathTex((r'S',r"S'")[i],font_size=32).move_to([(-3.5,3.5)[i],2.8,0]))
            self.add(Line(o+LEFT*.35,o+RIGHT*4.5,color=GRAY),Line(o,o+UP*2.85,color=GRAY))
            self.add(MathTex((r'x',r"x'")[i],font_size=28).next_to(o+RIGHT*4.5,DOWN,buff=.12),MathTex((r'y',r"y'")[i],font_size=28).next_to(o+UP*2.85,LEFT,buff=.12))
            # Identical scale and launch height in both panels; cart deck is y=0.
            if i == 0:
                path = ParametricFunction(lambda t:o+SCALE*state(t)[0],t_range=[0,T],color=BLUE,stroke_width=2)
            else:
                path = Line(o,o+UP*SCALE*VY**2/(2*G),color=BLUE,stroke_width=2)
            self.add(DashedVMobject(path,num_dashes=24))
            def point(i=i): return ORIGINS[i]+SCALE*state(clock.get_value())[i]
            def cart(i=i):
                x = ORIGINS[i]+RIGHT*(SCALE*U*clock.get_value() if i==0 else 0)
                deck = Rectangle(width=.65,height=.25,color=GRAY,fill_opacity=.35).move_to(x+DOWN*.125)
                return VGroup(deck,*[Circle(radius=.075,color=GRAY,fill_opacity=1).move_to(x+RIGHT*d+DOWN*.31) for d in (-.22,.22)])
            vehicle=cart();vehicle.add_updater(lambda m,f=cart:m.become(f()))
            dot=Dot(point(),radius=.085,color=WHITE);dot.add_updater(lambda m,f=point:m.move_to(f()))
            def velocity(i=i,f=point):
                v=state(clock.get_value())[2+i]*.10
                if np.linalg.norm(v)<.015: return VGroup()
                return planar_arrow(f(),f()+v,GREEN,head_length=.16,head_radius=.065)
            def acceleration(f=point): return planar_arrow(f()+RIGHT*.24,f()+RIGHT*.24+DOWN*.72,PURPLE,head_length=.16,head_radius=.065)
            self.add(vehicle,always_redraw(velocity),always_redraw(acceleration),dot)
        self.add(MathTex(r'x\prime=x-ut,\qquad y\prime=y',font_size=34).move_to([0,-2.65,0]))
        self.add(MathTex(r'\vec{\rm v}',color=GREEN,font_size=32).move_to([-3.3,-3.35,0]),Text('Velocity',font_size=24,color=GREEN).move_to([-2.35,-3.35,0]),MathTex(r'\vec a',color=PURPLE,font_size=32).move_to([.25,-3.35,0]),Text('Acceleration (offset)',font_size=24,color=PURPLE).move_to([2.25,-3.35,0]))
        self.wait(1)
        self.play(clock.animate.set_value(T),run_time=8,rate_func=linear)
        self.wait(2)  # Freeze the instant just before contact; no collision modeled.
