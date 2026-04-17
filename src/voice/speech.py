import azure.cognitiveservices.speech as speechsdk

from src.config.settings import settings


class SpeechService:
    def __init__(self) -> None:
        self._config = speechsdk.SpeechConfig(
            subscription=settings.azure_speech_key,
            region=settings.azure_speech_region,
        )
        self._config.speech_synthesis_voice_name = settings.azure_speech_voice
        self._config.speech_recognition_language = settings.azure_speech_language

    def synthesize(self, text: str) -> bytes:
        synthesizer = speechsdk.SpeechSynthesizer(
            speech_config=self._config,
            audio_config=None,
        )
        result = synthesizer.speak_text_async(text).get()
        if result.reason != speechsdk.ResultReason.SynthesizingAudioCompleted:
            raise RuntimeError(f"TTS failed: {result.reason}")
        return result.audio_data

    def transcribe(self, audio: bytes) -> str:
        stream = speechsdk.audio.PushAudioInputStream()
        stream.write(audio)
        stream.close()
        audio_config = speechsdk.audio.AudioConfig(stream=stream)
        recognizer = speechsdk.SpeechRecognizer(
            speech_config=self._config,
            audio_config=audio_config,
        )
        result = recognizer.recognize_once()
        if result.reason != speechsdk.ResultReason.RecognizedSpeech:
            raise RuntimeError(f"STT failed: {result.reason}")
        return result.text
