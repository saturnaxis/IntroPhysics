"""Right-handed Cartesian component construction, fixed orthographic-style view."""
from manim import *
import numpy as np

class CartesianComponents(ThreeDScene):
    def construct(self):
        self.camera.background_color = WHITE
        self.set_camera_orientation(phi=65*DEGREES, theta=-55*DEGREES, zoom=.65)
        axes = ThreeDAxes(x_range=[0,5,1], y_range=[0,5,1], z_range=[0,5,1], x_length=5, y_length=5, z_length=5, axis_config=dict(color=GRAY))
        self.play(Create(axes))
        def label(tex, point, color=BLACK):
            obj = MathTex(tex, color=color, font_size=32).move_to(axes.c2p(*point))
            self.add_fixed_orientation_mobjects(obj)
            return obj
        for tex, point in [('x',(5.3,0,0)),('y',(0,5.3,0)),('z',(0,0,5.3))]:
            label(tex,point)
        colors=['#a45b13','#39835a','#205b9b']
        basis=VGroup()
        for v,c in zip(np.eye(3),colors):
            basis.add(Arrow3D(axes.c2p(0,0,0),axes.c2p(*v),color=c,thickness=.025,height=.16,base_radius=.07))
        self.play(*[Create(a) for a in basis]); basis_labels = [label(tex, point, c) for tex, point, c in zip([r"\hat i", r"\hat j", r"\hat k"], [(1.2,-.3,0),(-.3,1.2,0),(-.35,0,1.2)], colors)]
        self.wait(2); self.play(FadeOut(basis), *[FadeOut(obj) for obj in basis_labels])
        points=[(0,0,0),(4,0,0),(4,3,0),(4,3,2)]
        for a,b,c,tex,offset in zip(points,points[1:],colors,[r'4\hat i',r'3\hat j',r'2\hat k'],[(0,-.4,0),(.35,0,0),(.4,0,0)]):
            self.play(Create(Arrow3D(axes.c2p(*a),axes.c2p(*b),color=c,thickness=.035,height=.23,base_radius=.09)))
            label(tex,(np.array(a)+np.array(b))/2+offset,c); self.wait(1)
        self.play(Create(Arrow3D(axes.c2p(*points[0]),axes.c2p(*points[-1]),color='#80569b',thickness=.04,height=.25,base_radius=.1)))
        label(r'\vec A',(2,1.5,2.0),'#80569b')
        equation=MathTex(r'\vec A=4\hat i+3\hat j+2\hat k,\quad A=\sqrt{29}',color=BLACK,font_size=34).to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(equation); self.wait(5)
