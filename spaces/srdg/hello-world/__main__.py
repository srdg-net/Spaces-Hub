import gradio as gr
from PIL import Image


def modify_image(image: Image.Image):
    image = image.convert("RGB")
    resized = image.resize((max(1, image.width // 2), max(1, image.height // 2)))
    r, g, b = resized.split()
    
    return r, g, b


demo = gr.Interface(
    fn=modify_image,
    inputs=gr.Image(type="pil", label="Upload an image"),
    outputs=[
        gr.Image(label="Red channel"),
        gr.Image(label="Green channel"),
        gr.Image(label="Blue channel"),
    ],
    title="RGB Splitter",
    description="Upload an image to see its red, green, and blue channels.",
)

if __name__ == "__main__":
    demo.launch(theme=gr.themes.Monochrome(), share=False)