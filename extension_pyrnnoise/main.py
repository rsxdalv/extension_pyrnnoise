import gradio as gr


def pyrnnoise_ui():
    gr.Markdown(
        """
    # Pyrnnoise
    
    This is a template extension. Replace this content with your extension's functionality.
    
    To use it, simply modify this UI and add your custom logic.
    """
    )
    
    # Add your UI components here
    # Example:
    # with gr.Row():
    #     with gr.Column():
    #         input_text = gr.Textbox(label="Input")
    #         button = gr.Button("Process")
    #     with gr.Column():
    #         output_text = gr.Textbox(label="Output")
    # 
    # button.click(
    #     fn=your_processing_function,
    #     inputs=[input_text],
    #     outputs=[output_text],
    #     api_name="pyrnnoise",
    # )


def extension__tts_generation_webui():
    pyrnnoise_ui()
    
    return {
        "package_name": "extension_pyrnnoise",
        "name": "Pyrnnoise",
        "requirements": "git+https://github.com/yourusername/extension_pyrnnoise@main",
        "description": "A template extension for TTS Generation WebUI",
        "extension_type": "interface",
        "extension_class": "tools",
        "author": "Your Name",
        "extension_author": "Your Name",
        "license": "MIT",
        "website": "https://github.com/yourusername/extension_pyrnnoise",
        "extension_website": "https://github.com/yourusername/extension_pyrnnoise",
        "extension_platform_version": "0.0.1",
    }


if __name__ == "__main__":
    if "demo" in locals():
        locals()["demo"].close()
    with gr.Blocks() as demo:
        with gr.Tab("Pyrnnoise", id="pyrnnoise"):
            pyrnnoise_ui()

    demo.launch(
        server_port=7772,  # Change this port if needed
    )
