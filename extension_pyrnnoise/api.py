import librosa
import numpy as np

from tts_webui.utils.manage_model_state import manage_model_state


@manage_model_state("pyrnnoise")
def get_model(model_name="just_a_placeholder"):
    from pyrnnoise import RNNoise

    denoiser = RNNoise(sample_rate=48000)
    return denoiser


def to_floating_point(audio: np.ndarray):
    return audio.astype(np.float32) / 32768.0


def process_audio(audio):
    sample_rate, audio_data = audio
    model = get_model(model_name="just_a_placeholder")

    target_sr = 48000
    audio_opt = librosa.resample(
        to_floating_point(audio_data), orig_sr=sample_rate, target_sr=target_sr
    )
    audios = []
    for speech_prob, denoised_audio in model.denoise_chunk(audio_opt):
        # print(f"Speech probability: {speech_prob}")
        audios.append(denoised_audio)
    result = np.concatenate(audios, axis=-1)
    return (target_sr, result[0])
