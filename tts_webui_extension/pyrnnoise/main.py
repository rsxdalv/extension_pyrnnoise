import gradio as gr

from .api import process_audio


def pyrnnoise_ui():
    gr.Markdown(
        """
    # PyRNNoise
    
    RNNoise is a noise suppression library based on a recurrent neural network.

    """
    )

    with gr.Row():
        with gr.Column():
            input_audio = gr.Audio(label="Input Audio", type="numpy")
            button = gr.Button("Denoise")
        with gr.Column():
            output_audio = gr.Audio(label="Denoised Audio", type="numpy")
    button.click(
        fn=process_audio,
        inputs=[input_audio],
        outputs=[output_audio],
        api_name="pyrnnoise",
    )


def extension__tts_generation_webui():
    pyrnnoise_ui()

    return {
        "package_name": "tts_webui_extension.pyrnnoise",
        "name": "PyRNNoise",
        "requirements": "git+https://github.com/rsxdalv/tts_webui_extension.pyrnnoise@main",
        "description": "A template extension for TTS Generation WebUI",
        "extension_type": "interface",
        "extension_class": "audio-conversion",
        "author": "rsxdalv",
        "extension_author": "rsxdalv",
        "license": "MIT",
        "website": "https://github.com/rsxdalv/tts_webui_extension.pyrnnoise",
        "extension_website": "https://github.com/rsxdalv/tts_webui_extension.pyrnnoise",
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
