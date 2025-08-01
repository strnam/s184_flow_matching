# Flow Model Animation

This project uses the Manim library to create an animation of a vector flow field similar to the image provided.

## Requirements

- Python 3.7+
- Manim dependencies (Cairo, ffmpeg, etc.)
- Python packages in requirements.txt

## Installation

1. Install Manim dependencies:
   ```
   # Ubuntu/Debian
   sudo apt update
   sudo apt install libcairo2-dev ffmpeg texlive-full
   
   # macOS
   brew install cairo ffmpeg pango pkg-config
   ```

2. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

Run the animation with:

```bash
# For low quality (faster render)
manim -pql flow_animation.py FlowModelAnimation

# For high quality
manim -pqh flow_animation.py FlowModelAnimation
```

## Customizing the Flow Field

To modify the flow pattern, edit the `vector_field_func` function in `flow_animation.py`. The current implementation creates a flow field that resembles the one in the reference image.
