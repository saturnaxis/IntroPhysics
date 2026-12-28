"""Chapter 3 author-render candidates; run with Manim Community Cairo."""
from pathlib import Path
import numpy as np
from manim import *
from smooth_arrows import BACKGROUND, planar_arrow, arrow_geometry

ASSETS = Path(__file__).resolve().parent / 'chapter03_assets'

def position(t): return 4*t-t*t

def velocity(t): return 4-2*t

def acceleration(t): return -2+0*t

def secant(t,h): return 4-2*t-h

def gazelle(t): return 10*t

def cheetah(t): return 2*t*t

def axes(x_range,y_range,width,height,center,y_label):
    ax = Axes(x_range=x_range,y_range=y_range,x_length=width,y_length=height,tips=False,axis_config={'color':GREY_B,'include_numbers':True,'font_size':24,'stroke_width':2}).move_to(center)
    labels = VGroup(MathTex('t\\ (\\mathrm{s})',font_size=28).next_to(ax.x_axis,DOWN,buff=.22),MathTex(y_label,font_size=28).next_to(ax.y_axis,LEFT,buff=.2))
    return ax,labels

def clock(tracker,center):
    value = DecimalNumber(0,num_decimal_places=2,font_size=32)
    value.add_updater(lambda m: m.set_value(round(tracker.get_value(),2)) if m.get_value()!=round(tracker.get_value(),2) else None)
    return VGroup(MathTex('t=',font_size=32),value,MathTex('\\mathrm{s}',font_size=32)).arrange(RIGHT,buff=.12).move_to(center)

class SecantToTangent(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND
        ax,labels = axes([0,4,1],[0,5,1],7.2,4.6,LEFT*1.95+UP*.35,r'x\ (\mathrm{m})')
        f = lambda t: position(t)+1
        curve = ax.plot(f,x_range=[0,4],color=BLUE_B,stroke_width=3)
        samples = VGroup(*[Dot(ax.c2p(t,f(t)),radius=.045,color=BLUE_B) for t in np.arange(0,4.01,.25)])
        q = 1.; h = ValueTracker(1.)
        p = ax.c2p(q,f(q))
        endpoint = lambda: ax.c2p(q+h.get_value(),f(q+h.get_value()))
        corner = lambda: ax.c2p(q+h.get_value(),f(q))
        line = always_redraw(lambda: DashedLine(p,endpoint(),color=YELLOW,stroke_width=4,dash_length=.10))
        guides = always_redraw(lambda: VGroup(DashedLine(p,corner(),color=GREY_B,dash_length=.07),DashedLine(corner(),endpoint(),color=GREY_B,dash_length=.07)))
        point = Dot(endpoint(),color=YELLOW,radius=.07)
        point.add_updater(lambda m:m.move_to(endpoint()))
        base = Dot(p,color=ORANGE,radius=.07)
        tangent = Line(ax.c2p(q-.375,f(q)-.375*velocity(q)),ax.c2p(q+.375,f(q)+.375*velocity(q)),color=ORANGE,stroke_width=6)
        formula = MathTex(r'\bar v=\frac{\Delta x}{\Delta t}',font_size=42,color=YELLOW).move_to([4.35,2.15,0])
        hnum = DecimalNumber(1,num_decimal_places=2,font_size=32); hnum.add_updater(lambda m:m.set_value(h.get_value()))
        snum = DecimalNumber(1,num_decimal_places=2,font_size=32,color=YELLOW); snum.add_updater(lambda m:m.set_value(secant(q,h.get_value())))
        hrow = VGroup(MathTex(r'\Delta t=',font_size=32),hnum,MathTex(r'\mathrm{s}',font_size=32)).arrange(RIGHT).move_to([4.35,.9,0])
        srow = VGroup(MathTex(r'\bar v=',font_size=32,color=YELLOW),snum,MathTex(r'\mathrm{m/s}',font_size=32)).arrange(RIGHT).move_to([4.35,.05,0])
        limit = MathTex(r'v(1)=2\ \mathrm{m/s}',font_size=36,color=ORANGE).move_to([4.35,-1.3,0])
        self.play(Create(ax),FadeIn(labels),Create(curve),FadeIn(samples)); self.play(FadeIn(base),FadeIn(point),Create(line),Create(guides),Write(formula),FadeIn(hrow),FadeIn(srow))
        self.wait(1); self.play(h.animate.set_value(.05),run_time=4,rate_func=linear); self.wait(1)
        self.remove(line,guides,point); self.play(Create(tangent),Write(limit)); self.wait(2)
        self.play(FadeOut(hrow),FadeOut(srow),Transform(formula,MathTex(r'v=\lim_{\Delta t\to0}\bar v',font_size=38,color=ORANGE).move_to(formula))); self.wait(2)

class MotionGraphs(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND
        t = ValueTracker(0)
        track = NumberLine(x_range=[0,4,1],length=4.25,include_numbers=True,font_size=26,color=GREY_B).move_to([-3.35,-.1,0])
        cart = ImageMobject(str(ASSETS/'cart.png')).scale_to_fit_width(1.05)
        cart.move_to(track.n2p(position(0))+UP*.48)
        cart.add_updater(lambda m:m.move_to(track.n2p(position(t.get_value()))+UP*.48))
        anchor = lambda: track.n2p(position(t.get_value()))
        v_arrow = planar_arrow(anchor()+UP*1.1,anchor()+UP*1.1+RIGHT*.24*velocity(0),BLUE_B)
        def update_velocity(m):
            start = anchor()+UP*1.1
            delta = .24*velocity(t.get_value())
            m[0].move_to(start)
            if abs(delta)<1e-6:
                m[1].set_stroke(opacity=0); m[2].set_fill(opacity=0)
                return
            tip,base,height,radius = arrow_geometry(start,start+RIGHT*delta,1.,.24,.10)
            normal = UP*np.sign(delta)
            m[1].put_start_and_end_on(start,base).set_stroke(opacity=1)
            m[2].set_points_as_corners([tip,base+radius*normal,base-radius*normal,tip]).set_fill(opacity=1)
        v_arrow.add_updater(update_velocity)
        a_arrow = planar_arrow(anchor()+UP*1.65,anchor()+UP*1.65+LEFT*.65,ORANGE)
        a_arrow.add_updater(lambda m:m.shift(anchor()+UP*1.65-m[0].get_center()))
        v_label = MathTex('v',color=BLUE_B,font_size=28)
        a_label = MathTex('a',color=ORANGE,font_size=28)
        for label,arrow in [(v_label,v_arrow),(a_label,a_arrow)]:
            label.next_to(arrow[0],UP,buff=.12)
            label.add_updater(lambda m,arrow=arrow:m.next_to(arrow[0],UP,buff=.12))
        self.add(track,MathTex(r'x\ (\mathrm{m})',font_size=28).next_to(track,DOWN,buff=.55),cart,v_arrow,a_arrow,v_label,a_label,clock(t,[-3.35,-2,0]))
        for f,yr,label,color,y in [(position,[0,4,2],r'x\ (\mathrm{m})',WHITE,2.55),(velocity,[-4,4,4],r'v\ (\mathrm{m/s})',BLUE_B,.05),(acceleration,[-3,1,2],r'a\ (\mathrm{m/s^2})',ORANGE,-2.25)]:
            ax = Axes(x_range=[0,4,1],y_range=yr,x_length=4.4,y_length=1.25,tips=False,axis_config={'color':GREY_B,'font_size':24,'stroke_width':2},x_axis_config={'include_numbers':False},y_axis_config={'include_numbers':True})
            ax.shift(np.array([1.35,y-.625,0])-ax.c2p(0,yr[0]))
            ticks = VGroup(*[MathTex(str(k),font_size=23).move_to(ax.c2p(k,yr[0])+DOWN*.22) for k in range(1,5)])
            xlabel = MathTex(r't\ (\mathrm{s})',font_size=24).move_to(ax.c2p(2,yr[0])+DOWN*.57)
            ylabel = MathTex(label,font_size=24).next_to(ax.y_axis,LEFT,buff=.22)
            lab = VGroup(ticks,xlabel,ylabel)
            graph = ax.plot(f,x_range=[0,4],color=color,stroke_width=3)
            dot = Dot(ax.c2p(0,f(0)),color=color,radius=.065)
            dot.add_updater(lambda m,ax=ax,f=f:m.move_to(ax.c2p(t.get_value(),f(t.get_value()))))
            cursor = DashedLine(ax.c2p(0,yr[0]),ax.c2p(0,yr[1]),color=GREY_B,dash_length=.07)
            cursor.add_updater(lambda m,ax=ax,yr=yr:m.shift(ax.c2p(t.get_value(),yr[0])-m.get_start()))
            self.add(ax,lab,graph,cursor,dot)
        self.wait(1); self.play(t.animate.set_value(2),run_time=4,rate_func=linear)
        note = MathTex(r'v=0,\quad a=-2\ \mathrm{m/s^2}',font_size=32).move_to([-3.35,-2.85,0]); self.play(Write(note)); self.wait(2); self.play(FadeOut(note)); self.play(t.animate.set_value(4),run_time=4,rate_func=linear); self.wait(2)

class PursuitMotion(Scene):
    def construct(self):
        self.camera.background_color = BACKGROUND
        t = ValueTracker(0)
        ax,labels = axes([0,5,1],[0,50,10],5.2,5.1,[3.75,.25,0],r'x\ (\mathrm{m})')
        self.add(ax,labels,ax.plot(gazelle,x_range=[0,5],color=BLUE_B),ax.plot(cheetah,x_range=[0,5],color=ORANGE))
        track = NumberLine(x_range=[0,50,10],length=4.0,include_numbers=True,font_size=24,color=GREY_B).move_to([-3.7,-.65,0])
        self.add(track,MathTex(r'x\ (\mathrm{m})',font_size=28).next_to(track,DOWN,buff=.55),clock(t,[-3.7,-2,0]))
        # Separate lanes keep the animals visible even at equal positions.
        # Sprite centers mark the modeled positions; body sizes are illustrative.
        for f,color,name,y,width in [(gazelle,BLUE_B,'gazelle',.75,1.25),(cheetah,ORANGE,'cheetah',2.05,1.45)]:
            marker = ImageMobject(str(ASSETS/(name+'.png'))).scale_to_fit_width(width)
            marker.move_to(track.n2p(f(0))+UP*y)
            marker.add_updater(lambda m,f=f,y=y:m.move_to(track.n2p(f(t.get_value()))+UP*y))
            dot = Dot(ax.c2p(0,f(0)),color=color,radius=.08)
            dot.add_updater(lambda m,f=f:m.move_to(ax.c2p(t.get_value(),f(t.get_value()))))
            lane = Text(name.capitalize(),font_size=25,color=color).move_to(track.n2p(0)+UP*(y+.75)+RIGHT*.35)
            self.add(marker,dot,lane)
        self.wait(1); self.play(t.animate.set_value(2.5),run_time=5,rate_func=linear)
        note = Text('Equal speeds, different positions',font_size=26).move_to([-3.7,-2.85,0]); self.play(Write(note)); self.wait(2); self.play(FadeOut(note)); self.play(t.animate.set_value(5),run_time=5,rate_func=linear)
        self.play(Create(Circle(radius=.18,color=YELLOW).move_to(ax.c2p(5,50))),Write(MathTex(r't=5\ \mathrm{s},\quad x=50\ \mathrm{m}',font_size=32,color=YELLOW).move_to([-3.7,-2.85,0]))); self.wait(3)
