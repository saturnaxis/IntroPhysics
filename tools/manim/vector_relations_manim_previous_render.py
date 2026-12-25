"""Figure 2.4: free-vector relationships; render with Manim Community."""
import numpy as np
from manim import *

A = np.array([2., 1.])
BLUE_A, ORANGE_B = '#205b9b', '#a45b13'

# Preview proportions: shaft 3, wing length 21, half-angle 25°, tail radius 5.
# Scene conversion: 160 preview units correspond to 2.5 scene units.
PREVIEW_SCALE = 2.5/160

def draw_vector(start, end, color):
    """Reusable planar arrow with exact centerline endpoints and a joined open tip."""
    start, end = np.asarray(start), np.asarray(end)
    length = np.linalg.norm(end-start)
    dot = Dot(start, radius=5*PREVIEW_SCALE, color=color)
    if length < 1e-6:
        return VGroup(dot)
    unit = (end-start)/length
    normal = np.array([-unit[1], unit[0], 0.])
    wing = min(21*PREVIEW_SCALE, .35*length)
    theta = 25*DEGREES
    back = end-wing*np.cos(theta)*unit
    offset = wing*np.sin(theta)*normal
    shaft = Line(start, end, color=color, stroke_width=3, cap_style=CapStyleType.ROUND)
    tip = VMobject(color=color, stroke_width=3, joint_type=LineJointType.ROUND, cap_style=CapStyleType.ROUND)
    tip.set_points_as_corners([back+offset, end, back-offset])
    return VGroup(shaft, tip, dot)

class VectorRelationships(Scene):
    def construct(self):
        self.camera.background_color = WHITE
        grid = NumberPlane(x_range=[-5, 5, 1], y_range=[-2.5, 2.5, 1], x_length=11, y_length=5.5, background_line_style=dict(stroke_color='#d5d9df', stroke_width=1.4, stroke_opacity=1), axis_config=dict(stroke_opacity=0), faded_line_ratio=0)
        self.add(grid)
        def point(v):
            return grid.c2p(*v)
        def arrow(tail, vector, color):
            return draw_vector(point(tail), point(tail+vector), color)
        a_tail = np.array([-3.6,.9])
        b_tail = np.array([.1,-1.5])
        reference = arrow(a_tail,A,BLUE_A)
        self.play(Create(reference))
        a_label = MathTex(r'\vec A', color=BLUE_A).scale(1).move_to(point(a_tail+A/2)+UP*.45)
        self.add(a_label)
        tx, ty, bx, by = [ValueTracker(v) for v in [-.9,-1.5,*A]]
        def tail():
            return np.array([tx.get_value(),ty.get_value()])
        def vector():
            return np.array([bx.get_value(),by.get_value()])
        comparison = always_redraw(lambda: arrow(tail(),vector(),ORANGE_B))
        b_label = MathTex(r'\vec B', color=ORANGE_B).scale(1)
        def place_label(mob):
            v = vector()
            length = np.linalg.norm(v)
            # Smoothly blend to a fixed downward offset near zero; avoid a sign flip.
            normal = np.array([v[1],-v[0],0.])/max(length,.25)
            fallback = max(0.,1-length/.25)*DOWN
            direction = normal+fallback
            if np.linalg.norm(direction) < .15:
                direction = DOWN
            direction = direction/np.linalg.norm(direction)
            # Bounding-box support distance plus clearance from the shaft.
            clearance = .16 + .5*(abs(direction[0])*mob.width+abs(direction[1])*mob.height)
            mob.move_to(point(tail()+v/2)+clearance*direction)
        b_label.add_updater(place_label)
        self.add(comparison,b_label)
        heading = Text('Equal vectors', font='DejaVu Sans', color=BLACK, font_size=36).to_edge(UP,buff=.22)
        equation = MathTex(r'\vec B=\vec A', color=BLACK).to_edge(DOWN,buff=.25)
        self.add(heading,equation)
        self.play(tx.animate.set_value(b_tail[0]),ty.animate.set_value(b_tail[1]),run_time=3)
        self.wait(4)
        def stage(name, formula, target, destination=b_tail):
            new_heading = Text(name, font='DejaVu Sans', color=BLACK, font_size=36).to_edge(UP,buff=.22)
            new_equation = MathTex(formula,color=BLACK).to_edge(DOWN,buff=.25)
            self.play(Transform(heading,new_heading),FadeOut(equation),run_time=.5)
            self.play(tx.animate.set_value(destination[0]),ty.animate.set_value(destination[1]),bx.animate.set_value(target[0]),by.animate.set_value(target[1]),run_time=3)
            equation.become(new_equation)
            self.play(FadeIn(equation),run_time=.5)
            self.wait(4)
        stage('Parallel vectors',r'\vec B=1.5\vec A',1.5*A)
        stage('Antiparallel vectors',r'\vec B=-1.5\vec A',-1.5*A,np.array([3.2,-.1]))
        stage('Negative vectors',r'\vec B=-\vec A',-A,np.array([3.2,-.1]))
        self.play(FadeOut(equation),Transform(heading,Text('Orthogonal vectors',font='DejaVu Sans',color=BLACK,font_size=36).to_edge(UP,buff=.22)),run_time=.5)
        self.remove(comparison,b_label)
        tx.set_value(1.5); ty.set_value(-.8); bx.set_value(A[0]); by.set_value(A[1])
        self.add(comparison,b_label)
        angle = ValueTracker(0)
        def rotate(mob,alpha):
            theta = alpha*PI/2
            mob.set_value(theta)
            bx.set_value(A[0]*np.cos(theta)-A[1]*np.sin(theta))
            by.set_value(A[0]*np.sin(theta)+A[1]*np.cos(theta))
        self.play(UpdateFromAlphaFunc(angle,rotate),run_time=3)
        bx.set_value(-1); by.set_value(2)
        equation.become(MathTex(r'\vec A\cdot\vec B=0',color=BLACK).to_edge(DOWN,buff=.25))
        self.play(FadeIn(equation)); self.wait(4)
        self.play(FadeOut(equation),Transform(heading,Text('Scalar multiples',font='DejaVu Sans',color=BLACK,font_size=36).to_edge(UP,buff=.22)),run_time=.5)
        self.remove(comparison,b_label)
        tx.set_value(.1); ty.set_value(-1.5); bx.set_value(1.); by.set_value(.5)
        self.add(comparison,b_label)
        k = ValueTracker(.5)
        scalar = DecimalNumber(.5,num_decimal_places=2,color=BLACK)
        scalar.add_updater(lambda m: m.set_value(k.get_value()))
        readout = VGroup(MathTex(r'\vec B=k\vec A,\quad k=',color=BLACK),scalar).arrange(RIGHT,buff=.15).to_edge(DOWN,buff=.25)
        self.add(readout)
        def scale_to(mob,alpha,target,initial):
            value = initial+(target-initial)*alpha
            mob.set_value(value)
            bx.set_value(value*A[0]); by.set_value(value*A[1])
        for target,destination in [(2.,np.array([.1,-1.5])),(-1.,np.array([3.2,-.1])),(0.,np.array([3.2,-.1]))]:
            initial = k.get_value()
            self.play(UpdateFromAlphaFunc(k,lambda mob,alpha: scale_to(mob,alpha,target,initial)),tx.animate.set_value(destination[0]),ty.animate.set_value(destination[1]),run_time=3)
            self.wait(4)
        self.play(FadeOut(readout),Transform(heading,Text('Zero scaling',font='DejaVu Sans',color=BLACK,font_size=36).to_edge(UP,buff=.22)))
        equation.become(MathTex(r'\vec B=\vec 0\quad\text{(no defined direction)}',color=BLACK).to_edge(DOWN,buff=.25))
        self.play(FadeIn(equation)); self.wait(4)

        # Final comparison plate: identical scale in every panel, suitable as a poster.
        self.play(FadeOut(VGroup(grid,reference,a_label,heading,equation)),run_time=.6)
        self.remove(comparison,b_label)
        panels = VGroup()
        cases = [('Equal',A,r'\vec B=\vec A'),('Parallel',1.5*A,r'\vec B=1.5\vec A'),('Antiparallel',-1.5*A,r'\vec B=-1.5\vec A'),('Negative',-A,r'\vec B=-\vec A'),('Orthogonal',np.array([-1.,2.]),r'\vec A\cdot\vec B=0'),('Scalar multiple',.5*A,r'\vec B=0.5\vec A')]
        for name,v,formula in cases:
            plane = NumberPlane(x_range=[-3,3,1],y_range=[-2,2,1],x_length=3.6,y_length=2.4,background_line_style=dict(stroke_color='#d5d9df',stroke_width=.8,stroke_opacity=1),axis_config=dict(stroke_opacity=0),faded_line_ratio=0)
            at = np.array([-2.3,.55])
            bt = np.array([1.8,-.15]) if v[0]<0 else np.array([-1.8,-1.45])
            if name=='Orthogonal': bt = np.array([1.8,-1.35])
            av = draw_vector(plane.c2p(*at),plane.c2p(*(at+A)),BLUE_A)
            bv = draw_vector(plane.c2p(*bt),plane.c2p(*(bt+v)),ORANGE_B)
            al = MathTex(r'\vec A',color=BLUE_A,font_size=24).move_to(plane.c2p(*(at+A/2))+UP*.25)
            bl = MathTex(r'\vec B',color=ORANGE_B,font_size=24)
            normal = np.array([v[1],-v[0],0.])/np.linalg.norm(v)
            bl.move_to(plane.c2p(*(bt+v/2))+normal*(.12+.5*(abs(normal[0])*bl.width+abs(normal[1])*bl.height)))
            title = Text(name,font='DejaVu Sans',font_size=25,color=BLACK).next_to(plane,UP,buff=.12)
            eq = MathTex(formula,font_size=25,color=BLACK).next_to(plane,DOWN,buff=.12)
            panels.add(VGroup(plane,av,bv,al,bl,title,eq))
        panels.arrange_in_grid(rows=2,cols=3,buff=(.24,.22))
        panels.scale(min(12.9/panels.width,6.6/panels.height)).move_to(UP*.22)
        zero = MathTex(r'k=0:\quad\vec B=\vec 0\quad\text{(no defined direction)}',font_size=26,color=BLACK).to_edge(DOWN,buff=.18)
        self.play(FadeIn(panels),FadeIn(zero),run_time=1)
        self.wait(6)
