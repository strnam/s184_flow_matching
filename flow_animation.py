#!/usr/bin/env python3
from manim import *
import numpy as np

class FlowModelAnimation(Scene):
    def construct(self):
        # Define the grid size and spacing
        x_range = (-4, 4)
        y_range = (-4, 4)
        grid_size = 10
        grid_step = 0.8
        
        # Create the grid
        grid = NumberPlane(
            x_range=x_range,
            y_range=y_range,
            x_length=8,
            y_length=8,
            background_line_style={
                "stroke_color": RED_A,
                "stroke_width": 1,
                "stroke_opacity": 0.6
            }
        )
        
        # Create title
        title = Text("Flow - Example", font_size=48).to_edge(UP + LEFT)
        
        # Define the vector field function
        def vector_field_func(pos):
            x, y = pos[:2]
            # This creates a vector field that resembles the one in the image
            # Modifying these parameters will change the flow pattern
            norm = np.sqrt(x**2 + y**2) + 0.1
            return np.array([
                -0.5 * y / norm + 0.5,  # x component
                0.5 * x / norm,         # y component
                0
            ])
        
        # Create the vector field
        vector_field = ArrowVectorField(
            vector_field_func,
            x_range=x_range,
            y_range=y_range,
            delta_x=grid_step,
            delta_y=grid_step,
            length_func=lambda norm: 0.5 * norm,
            color=BLUE,
            stroke_width=2,
            max_tip_length_to_length_ratio=0.25,
            max_stroke_width_to_length_ratio=5,
        )
        
        # Animation sequence
        self.play(Create(grid))
        self.play(Write(title))
        self.play(Create(vector_field), run_time=2)
        self.wait(1)
        
        # Animate a particle flowing through the field
        dot = Dot(color=YELLOW).move_to([-3, -3, 0])
        self.play(Create(dot))
        
        # Create a path for the dot to follow based on the vector field
        def get_path():
            path = VMobject()
            position = np.array([-3, -3, 0])
            points = [position.copy()]
            
            for _ in range(100):
                direction = vector_field_func(position)
                direction = direction / np.linalg.norm(direction)
                position = position + 0.1 * direction
                points.append(position.copy())
            
            path.set_points_smoothly(points)
            return path
        
        path = get_path()
        self.play(MoveAlongPath(dot, path), run_time=5)
        self.wait(2)


if __name__ == "__main__":
    # Command line render
    # Run with "manim -pql flow_animation.py FlowModelAnimation" for low quality
    # or "manim -pqh flow_animation.py FlowModelAnimation" for high quality
    pass
