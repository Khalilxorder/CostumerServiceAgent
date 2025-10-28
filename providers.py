"""
AI Provider Abstractions for SecureVoice Platform
Supports multiple LLM, TTS, and ASR providers with simple/advanced modes
"""

from abc import ABC, abstractmethod
from typing import Optional, Dict, Any, List
import os
import logging
import time
import asyncio
from enum import Enum
from typing import Callable

logger = logging.getLogger(__name__)

# ============================================================================
# LLM PROVIDERS
# ============================================================================

class LLMProvider(ABC):
    """Abstract base class for LLM providers"""
    
    @abstractmethod
    def generate(self, prompt: str, system_prompt: str = None, **kwargs) -> str:
        """Generate text response"""
        pass
    
    @abstractmethod
    def is_available(self) -> bool:
        """Check if provider is configured and available"""
        pass


class OpenAILLM(LLMProvider):
    """OpenAI GPT provider"""
    
    def __init__(self, api_key: str, model: str = 'gpt-4.1-mini'):
        self.api_key = api_key
        self.model = model
        self.client = None
        
        if api_key:
            try:
                import openai
                self.client = openai.OpenAI(api_key=api_key)
                logger.info(f"OpenAI LLM initialized with model: {model}")
            except Exception as e:
                logger.error(f"Failed to initialize OpenAI: {e}")
    
    def generate(self, prompt: str, system_prompt: str = None, **kwargs) -> str:
        if not self.client:
            return "OpenAI not configured"
        
        try:
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=kwargs.get('max_tokens', 150),
                temperature=kwargs.get('temperature', 0.7)
            )
            
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"OpenAI generation failed: {e}")
            return f"Error: {str(e)}"
    
    def is_available(self) -> bool:
        return self.client is not None


class GoogleLLM(LLMProvider):
    """Google Gemini provider"""
    
    def __init__(self, api_key: str, model: str = 'gemini-1.5-flash'):
        self.api_key = api_key
        self.model = model
        self.client = None
        
        if api_key:
            try:
                import google.generativeai as genai
                genai.configure(api_key=api_key)
                self.client = genai.GenerativeModel(model)
                logger.info(f"Google Gemini initialized with model: {model}")
            except Exception as e:
                logger.error(f"Failed to initialize Google Gemini: {e}")
    
    def generate(self, prompt: str, system_prompt: str = None, **kwargs) -> str:
        if not self.client:
            return "Google Gemini not configured"
        
        try:
            full_prompt = prompt
            if system_prompt:
                full_prompt = f"{system_prompt}\n\nUser: {prompt}"
            
            response = self.client.generate_content(full_prompt)
            return response.text
        except Exception as e:
            logger.error(f"Google Gemini generation failed: {e}")
            return f"Error: {str(e)}"
    
    def is_available(self) -> bool:
        return self.client is not None


class AnthropicLLM(LLMProvider):
    """Anthropic Claude provider"""
    
    def __init__(self, api_key: str, model: str = 'claude-3-sonnet-20240229'):
        self.api_key = api_key
        self.model = model
        self.client = None
        
        if api_key:
            try:
                import anthropic
                self.client = anthropic.Anthropic(api_key=api_key)
                logger.info(f"Anthropic Claude initialized with model: {model}")
            except Exception as e:
                logger.error(f"Failed to initialize Anthropic: {e}")
    
    def generate(self, prompt: str, system_prompt: str = None, **kwargs) -> str:
        if not self.client:
            return "Anthropic Claude not configured"
        
        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=kwargs.get('max_tokens', 1024),
                system=system_prompt or "You are a helpful AI assistant.",
                messages=[{"role": "user", "content": prompt}]
            )
            
            return message.content[0].text
        except Exception as e:
            logger.error(f"Anthropic generation failed: {e}")
            return f"Error: {str(e)}"
    
    def is_available(self) -> bool:
        return self.client is not None


# ============================================================================
# TTS PROVIDERS
# ============================================================================

class TTSProvider(ABC):
    """Abstract base class for TTS providers"""
    
    @abstractmethod
    def synthesize(self, text: str, voice: str = None, **kwargs) -> bytes:
        """Synthesize text to speech audio"""
        pass
    
    @abstractmethod
    def is_available(self) -> bool:
        """Check if provider is configured and available"""
        pass
    
    @abstractmethod
    def list_voices(self) -> List[Dict[str, str]]:
        """List available voices"""
        pass


class OpenAITTS(TTSProvider):
    """OpenAI TTS provider"""
    
    def __init__(self, api_key: str, model: str = 'tts-1'):
        self.api_key = api_key
        self.model = model
        self.client = None
        
        if api_key:
            try:
                import openai
                self.client = openai.OpenAI(api_key=api_key)
                logger.info("OpenAI TTS initialized")
            except Exception as e:
                logger.error(f"Failed to initialize OpenAI TTS: {e}")
    
    def synthesize(self, text: str, voice: str = 'alloy', **kwargs) -> bytes:
        if not self.client:
            return b""
        
        try:
            response = self.client.audio.speech.create(
                model=self.model,
                voice=voice,
                input=text
            )
            return response.content
        except Exception as e:
            logger.error(f"OpenAI TTS synthesis failed: {e}")
            return b""
    
    def is_available(self) -> bool:
        return self.client is not None
    
    def list_voices(self) -> List[Dict[str, str]]:
        return [
            {'id': 'alloy', 'name': 'Alloy'},
            {'id': 'echo', 'name': 'Echo'},
            {'id': 'fable', 'name': 'Fable'},
            {'id': 'onyx', 'name': 'Onyx'},
            {'id': 'nova', 'name': 'Nova'},
            {'id': 'shimmer', 'name': 'Shimmer'}
        ]


class ElevenLabsTTS(TTSProvider):
    """ElevenLabs TTS provider"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.client = None
        
        if api_key:
            try:
                from elevenlabs.client import ElevenLabs
                self.client = ElevenLabs(api_key=api_key)
                logger.info("ElevenLabs TTS initialized")
            except Exception as e:
                logger.error(f"Failed to initialize ElevenLabs: {e}")
    
    def synthesize(self, text: str, voice: str = 'Rachel', **kwargs) -> bytes:
        if not self.client:
            return b""
        
        try:
            audio = self.client.generate(
                text=text,
                voice=voice,
                model="eleven_multilingual_v2"
            )
            return b''.join(audio)
        except Exception as e:
            logger.error(f"ElevenLabs synthesis failed: {e}")
            return b""
    
    def is_available(self) -> bool:
        return self.client is not None
    
    def list_voices(self) -> List[Dict[str, str]]:
        if not self.client:
            return []
        
        try:
            voices = self.client.voices.get_all()
            return [{'id': v.voice_id, 'name': v.name} for v in voices.voices]
        except:
            return [
                {'id': 'Rachel', 'name': 'Rachel'},
                {'id': 'Domi', 'name': 'Domi'},
                {'id': 'Bella', 'name': 'Bella'},
                {'id': 'Antoni', 'name': 'Antoni'},
                {'id': 'Elli', 'name': 'Elli'},
                {'id': 'Josh', 'name': 'Josh'}
            ]


class XTTSTTS(TTSProvider):
    """XTTS v2 Local Voice Cloning TTS - Advanced mode"""
    
    def __init__(self, model_dir: str = './models/xtts_v2', voice_embedding_dir: str = './voices'):
        self.model_dir = model_dir
        self.voice_embedding_dir = voice_embedding_dir
        self.model = None
        self._device = None
        self._gpu_available = False
        self._available_voices = {}
        
        self._detect_gpu()
        self._load_model()
        self._load_voice_embeddings()
    
    def _detect_gpu(self):
        """Detect GPU availability"""
        try:
            import torch
            self._gpu_available = torch.cuda.is_available()
            self._device = 'cuda' if self._gpu_available else 'cpu'
            if self._gpu_available:
                logger.info(f"GPU detected for XTTS: {torch.cuda.get_device_name(0)}")
            else:
                logger.info("GPU not available for XTTS, using CPU")
        except Exception as e:
            logger.warning(f"GPU detection failed: {e}, using CPU")
            self._device = 'cpu'
            self._gpu_available = False
    
    def _load_model(self):
        """Load XTTS model"""
        try:
            from TTS.models.gpt_tts import GPTTSModel
            from TTS.utils.manage import ModelManager
            
            logger.info(f"Loading XTTS model on {self._device}")
            manager = ModelManager()
            self.model = manager.load_model(model_name="xtts_v2", gpu=self._gpu_available)
            self.model.to(self._device)
            logger.info("XTTS model loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load XTTS model: {e}")
            self.model = None
    
    def _load_voice_embeddings(self):
        """Load available voice embeddings"""
        try:
            import os
            if os.path.exists(self.voice_embedding_dir):
                for voice_file in os.listdir(self.voice_embedding_dir):
                    if voice_file.endswith('.npy'):
                        voice_name = voice_file.replace('.npy', '')
                        self._available_voices[voice_name] = os.path.join(self.voice_embedding_dir, voice_file)
                logger.info(f"Loaded {len(self._available_voices)} voice embeddings")
            else:
                logger.warning(f"Voice embedding directory not found: {self.voice_embedding_dir}")
        except Exception as e:
            logger.error(f"Failed to load voice embeddings: {e}")
    
    def synthesize(self, text: str, voice: str = 'default', **kwargs) -> bytes:
        """Synthesize speech using XTTS"""
        if not self.model:
            logger.warning("XTTS model not loaded")
            return b""
        
        try:
            import numpy as np
            
            voice_path = self._available_voices.get(voice)
            if not voice_path:
                logger.warning(f"Voice not found: {voice}")
                return b""
            
            # Load voice embedding
            speaker_embedding = np.load(voice_path)
            
            # Synthesize
            logger.info(f"Synthesizing with voice: {voice}")
            wav = self.model.tts(text, speaker_embedding)
            
            # Convert to bytes
            import io
            import scipy.io.wavfile as wavfile
            
            buffer = io.BytesIO()
            wavfile.write(buffer, self.model.sample_rate, wav)
            return buffer.getvalue()
        except Exception as e:
            logger.error(f"XTTS synthesis failed: {e}")
            return b""
    
    def is_available(self) -> bool:
        return self.model is not None
    
    def list_voices(self) -> List[Dict[str, str]]:
        """List available voice embeddings"""
        return [{'id': name, 'name': f"XTTS - {name}"} for name in self._available_voices.keys()]


class GoogleTTS(TTSProvider):
    """Google Cloud Text-to-Speech provider"""
    
    def __init__(self, api_key: str = None):
        self.client = None
        
        try:
            from google.cloud import texttospeech
            self.client = texttospeech.TextToSpeechClient()
            logger.info("Google TTS initialized")
        except Exception as e:
            logger.error(f"Failed to initialize Google TTS: {e}")
    
    def synthesize(self, text: str, voice: str = 'en-US-Neural2-C', **kwargs) -> bytes:
        if not self.client:
            return b""
        
        try:
            from google.cloud import texttospeech
            
            synthesis_input = texttospeech.SynthesisInput(text=text)
            
            # Parse voice name
            parts = voice.split('-')
            language_code = f"{parts[0]}-{parts[1]}" if len(parts) >= 2 else "en-US"
            
            voice_params = texttospeech.VoiceSelectionParams(
                language_code=language_code,
                name=voice
            )
            
            audio_config = texttospeech.AudioConfig(
                audio_encoding=texttospeech.AudioEncoding.LINEAR16,
                speaking_rate=kwargs.get('speed', 1.0)
            )
            
            response = self.client.synthesize_speech(
                input=synthesis_input,
                voice=voice_params,
                audio_config=audio_config
            )
            
            return response.audio_content
        except Exception as e:
            logger.error(f"Google TTS synthesis failed: {e}")
            return b""
    
    def is_available(self) -> bool:
        return self.client is not None
    
    def list_voices(self) -> List[Dict[str, str]]:
        return [
            {'id': 'en-US-Neural2-C', 'name': 'US English (Neural2-C)'},
            {'id': 'en-US-Neural2-D', 'name': 'US English (Neural2-D)'},
            {'id': 'en-GB-Neural2-A', 'name': 'UK English (Neural2-A)'},
            {'id': 'en-GB-Neural2-B', 'name': 'UK English (Neural2-B)'}
        ]


class EdgeTTSTTS(TTSProvider):
    """Microsoft Edge (Azure) neural text-to-speech provider via edge-tts"""

    def __init__(self, default_voice: str = 'en-US-AriaNeural', rate_adjust: int = 0):
        self._edge_tts = None
        self.default_voice = default_voice
        self.rate_adjust = rate_adjust

        try:
            import edge_tts  # type: ignore

            self._edge_tts = edge_tts
            logger.info(f"Edge TTS initialized with default voice {self.default_voice}")
        except Exception as e:
            logger.error(f"Failed to initialize Edge TTS: {e}")

    def _build_rate(self, speed: Optional[float], rate_override: Optional[int]) -> str:
        """Translate requested speed/rate into Edge-tts rate string"""
        if rate_override is not None:
            return f"{rate_override:+d}%"

        if speed is None:
            return f"{self.rate_adjust:+d}%"

        # Convert multiplier (e.g., 1.1) to percentage delta
        percent = int(round((speed - 1.0) * 100))
        return f"{percent:+d}%"

    async def _synthesize_async(self, text: str, voice: str, rate: str) -> bytes:
        """Run edge-tts asynchronous streaming synthesis"""
        assert self._edge_tts is not None
        communicate = self._edge_tts.Communicate(text, voice=voice, rate=rate)
        audio = bytearray()

        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio.extend(chunk["data"])

        return bytes(audio)

    def synthesize(self, text: str, voice: str = None, **kwargs) -> bytes:
        if not self._edge_tts:
            logger.warning("Edge TTS requested but edge-tts library is unavailable")
            return b""

        selected_voice = voice or kwargs.get('voice') or self.default_voice
        speed = kwargs.get('speed')
        rate_override = kwargs.get('rate_adjust')
        rate = self._build_rate(speed, rate_override)

        try:
            return self._run_edge_tts_coroutine(
                self._synthesize_async(text, selected_voice, rate)
            )
        except Exception as e:
            logger.error(f"Edge TTS synthesis failed: {e}")
            return b""

    def is_available(self) -> bool:
        return self._edge_tts is not None

    def list_voices(self) -> List[Dict[str, str]]:
        if not self._edge_tts:
            return []

        async def _list_voices_async():
            voices = await self._edge_tts.list_voices()
            return [
                {
                    'id': voice['Name'],
                    'name': f"{voice['Locale']} - {voice['FriendlyName']}",
                    'language': voice['Locale'],
                    'gender': voice.get('Gender', 'unknown')
                }
                for voice in voices
            ]

        try:
            return self._run_edge_tts_coroutine(_list_voices_async())
        except Exception as e:
            logger.error(f"Edge TTS voice listing failed: {e}")
            # Provide a minimal fallback list
            return [
                {'id': 'en-US-AriaNeural', 'name': 'Aria (Female)', 'language': 'en-US', 'gender': 'female'},
                {'id': 'en-US-GuyNeural', 'name': 'Guy (Male)', 'language': 'en-US', 'gender': 'male'},
                {'id': 'en-GB-SoniaNeural', 'name': 'Sonia (Female)', 'language': 'en-GB', 'gender': 'female'}
            ]

    def _run_edge_tts_coroutine(self, coroutine):
        """Execute edge-tts async workloads safely from sync context."""
        try:
            return asyncio.run(coroutine)
        except RuntimeError as exc:
            # If an event loop is already running (e.g., inside SocketIO thread),
            # spin up a dedicated loop instead.
            if "already running" not in str(exc).lower():
                raise
            loop = asyncio.new_event_loop()
            try:
                asyncio.set_event_loop(loop)
                return loop.run_until_complete(coroutine)
            finally:
                asyncio.set_event_loop(None)
                loop.close()


# ============================================================================
# ASR PROVIDERS
# ============================================================================

class ASRProvider(ABC):
    """Abstract base class for ASR providers"""
    
    @abstractmethod
    def transcribe(self, audio: bytes, **kwargs) -> str:
        """Transcribe audio to text"""
        pass
    
    @abstractmethod
    def is_available(self) -> bool:
        """Check if provider is configured and available"""
        pass


class OpenAIASR(ASRProvider):
    """OpenAI Whisper API provider"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.client = None
        
        if api_key:
            try:
                import openai
                self.client = openai.OpenAI(api_key=api_key)
                logger.info("OpenAI Whisper API initialized")
            except Exception as e:
                logger.error(f"Failed to initialize OpenAI Whisper: {e}")
    
    def transcribe(self, audio: bytes, **kwargs) -> str:
        if not self.client:
            return ""
        
        try:
            import io
            audio_file = io.BytesIO(audio)
            audio_file.name = "audio.wav"
            
            transcript = self.client.audio.transcriptions.create(
                model="whisper-1",
                file=audio_file
            )
            
            return transcript.text
        except Exception as e:
            logger.error(f"OpenAI Whisper transcription failed: {e}")
            return ""
    
    def is_available(self) -> bool:
        return self.client is not None


class WhisperASR(ASRProvider):
    """Local Whisper ASR provider - Advanced mode"""
    
    def __init__(self, model_size: str = 'tiny'):
        self.model_size = model_size
        self.model = None
        self._device = None
        self._gpu_available = False
        
        self._detect_gpu()
        self._load_model()
    
    def _detect_gpu(self):
        """Detect GPU availability"""
        try:
            import torch
            self._gpu_available = torch.cuda.is_available()
            self._device = 'cuda' if self._gpu_available else 'cpu'
            if self._gpu_available:
                logger.info(f"GPU detected: {torch.cuda.get_device_name(0)}")
            else:
                logger.info("GPU not available, using CPU for Whisper")
        except Exception as e:
            logger.warning(f"GPU detection failed: {e}, using CPU")
            self._device = 'cpu'
            self._gpu_available = False
    
    def _load_model(self):
        """Load Whisper model (lazy loading)"""
        try:
            from faster_whisper import WhisperModel
            logger.info(f"Loading Whisper model ({self.model_size}) on {self._device}")
            self.model = WhisperModel(self.model_size, device=self._device, compute_type="float16" if self._gpu_available else "int8")
            logger.info("Whisper model loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load Whisper model: {e}")
            self.model = None
    
    def transcribe(self, audio: bytes, **kwargs) -> str:
        """Transcribe audio with chunking for long files"""
        if not self.model:
            logger.warning("Whisper model not loaded, transcription failed")
            return ""
        
        try:
            import io
            import wave
            
            # Write bytes to temp file for faster-whisper
            audio_buffer = io.BytesIO(audio)
            audio_buffer.seek(0)
            
            # Transcribe with streaming
            segments, info = self.model.transcribe(audio_buffer, language="en")
            
            # Combine segments
            text = " ".join([segment.text for segment in segments])
            logger.info(f"Transcribed {info.duration:.2f}s audio, language: {info.language}")
            return text
        except Exception as e:
            logger.error(f"Whisper transcription failed: {e}")
            return ""
    
    def is_available(self) -> bool:
        return self.model is not None


class GoogleASR(ASRProvider):
    """Google Cloud Speech-to-Text provider"""
    
    def __init__(self):
        self.client = None
        
        try:
            from google.cloud import speech
            self.client = speech.SpeechClient()
            logger.info("Google Speech-to-Text initialized")
        except Exception as e:
            logger.error(f"Failed to initialize Google Speech: {e}")
    
    def transcribe(self, audio: bytes, **kwargs) -> str:
        if not self.client:
            return ""
        
        try:
            from google.cloud import speech
            
            audio_obj = speech.RecognitionAudio(content=audio)
            config = speech.RecognitionConfig(
                encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
                sample_rate_hertz=kwargs.get('sample_rate', 8000),
                language_code=kwargs.get('language', 'en-US')
            )
            
            response = self.client.recognize(config=config, audio=audio_obj)
            
            transcript = ""
            for result in response.results:
                transcript += result.alternatives[0].transcript
            
            return transcript
        except Exception as e:
            logger.error(f"Google Speech transcription failed: {e}")
            return ""
    
    def is_available(self) -> bool:
        return self.client is not None


# ============================================================================
# PROVIDER FACTORY
# ============================================================================

"""
Circuit Breaker Pattern for AI Provider Reliability
Prevents cascade failures and provides automatic recovery
"""

class CircuitBreakerState(Enum):
    CLOSED = "closed"      # Normal operation
    OPEN = "open"          # Failing, reject requests
    HALF_OPEN = "half_open"  # Testing recovery

class CircuitBreaker:
    """Circuit breaker implementation for AI provider reliability"""

    def __init__(self, failure_threshold: int = 5, recovery_timeout: int = 60, expected_exception: Exception = Exception):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.expected_exception = expected_exception

        self.failures = 0
        self.last_failure_time = None
        self.state = CircuitBreakerState.CLOSED

    def call(self, func: Callable, *args, **kwargs) -> Any:
        """Execute function with circuit breaker protection"""
        if self.state == CircuitBreakerState.OPEN:
            if self._should_attempt_reset():
                self.state = CircuitBreakerState.HALF_OPEN
            else:
                raise Exception("Circuit breaker is OPEN - service unavailable")

        try:
            result = func(*args, **kwargs)
            self._on_success()
            return result
        except self.expected_exception as e:
            self._on_failure()
            raise e

    def _should_attempt_reset(self) -> bool:
        """Check if enough time has passed to attempt recovery"""
        if self.last_failure_time is None:
            return True
        return time.time() - self.last_failure_time >= self.recovery_timeout

    def _on_success(self):
        """Handle successful operation"""
        if self.state == CircuitBreakerState.HALF_OPEN:
            self.state = CircuitBreakerState.CLOSED
            self.failures = 0
            logger.info("Circuit breaker reset to CLOSED state")

    def _on_failure(self):
        """Handle failed operation"""
        self.failures += 1
        self.last_failure_time = time.time()

        if self.failures >= self.failure_threshold:
            self.state = CircuitBreakerState.OPEN
            logger.warning(f"Circuit breaker opened after {self.failures} failures")

    @property
    def is_open(self) -> bool:
        return self.state == CircuitBreakerState.OPEN

    @property
    def is_closed(self) -> bool:
        return self.state == CircuitBreakerState.CLOSED

    @property
    def is_half_open(self) -> bool:
        return self.state == CircuitBreakerState.HALF_OPEN


class AIProviderFactory:
    """Factory for creating AI provider instances with circuit breaker protection"""
    
    # Circuit breakers for each provider type
    _llm_circuit_breakers = {}
    _tts_circuit_breakers = {}
    _asr_circuit_breakers = {}
    
    @staticmethod
    def _get_or_create_circuit_breaker(breakers_dict: dict, provider_name: str) -> CircuitBreaker:
        """Get or create circuit breaker for a provider"""
        if provider_name not in breakers_dict:
            breakers_dict[provider_name] = CircuitBreaker(
                failure_threshold=3,  # Open after 3 failures
                recovery_timeout=60,   # Try to recover after 60 seconds
                expected_exception=Exception
            )
        return breakers_dict[provider_name]
    
    @staticmethod
    def create_llm(provider: str, config: dict) -> Optional[LLMProvider]:
        """Create LLM provider instance with circuit breaker protection"""
        circuit_breaker = AIProviderFactory._get_or_create_circuit_breaker(
            AIProviderFactory._llm_circuit_breakers, provider
        )
        
        if circuit_breaker.is_open:
            logger.warning(f"LLM provider '{provider}' circuit breaker is OPEN, trying fallback")
            # Try fallback providers
            fallback_providers = ['openai', 'google', 'anthropic']
            fallback_providers.remove(provider.lower())
            
            for fallback in fallback_providers:
                fallback_breaker = AIProviderFactory._get_or_create_circuit_breaker(
                    AIProviderFactory._llm_circuit_breakers, fallback
                )
                if not fallback_breaker.is_open:
                    logger.info(f"Using fallback LLM provider: {fallback}")
                    provider = fallback
                    circuit_breaker = fallback_breaker
                    break
            else:
                logger.error("All LLM providers have open circuit breakers")
                return None
        
        providers = {
            'openai': lambda: OpenAILLM(
                config.get('OPENAI_API_KEY'),
                config.get('OPENAI_DEFAULT_MODEL', 'gpt-4.1-mini')
            ),
            'google': lambda: GoogleLLM(
                config.get('GOOGLE_API_KEY'),
                config.get('GOOGLE_DEFAULT_MODEL', 'gemini-1.5-flash')
            ),
            'anthropic': lambda: AnthropicLLM(
                config.get('ANTHROPIC_API_KEY'),
                config.get('ANTHROPIC_DEFAULT_MODEL', 'claude-3-sonnet-20240229')
            ),
            'mock': lambda: MockLLM('mock')
        }
        
        factory = providers.get(provider.lower())
        if factory:
            try:
                instance = circuit_breaker.call(factory)
                return instance
            except Exception as e:
                logger.error(f"Failed to create LLM provider '{provider}': {e}")
                return None
        return None
    
    @staticmethod
    def create_tts(provider: str, config: dict) -> Optional[TTSProvider]:
        """Create TTS provider instance with circuit breaker protection"""
        circuit_breaker = AIProviderFactory._get_or_create_circuit_breaker(
            AIProviderFactory._tts_circuit_breakers, provider
        )
        
        if circuit_breaker.is_open:
            logger.warning(f"TTS provider '{provider}' circuit breaker is OPEN, trying fallback")
            # Try fallback providers
            fallback_providers = ['openai', 'elevenlabs', 'google', 'edge-tts']
            if provider.lower() in fallback_providers:
                fallback_providers.remove(provider.lower())
            
            for fallback in fallback_providers:
                fallback_breaker = AIProviderFactory._get_or_create_circuit_breaker(
                    AIProviderFactory._tts_circuit_breakers, fallback
                )
                if not fallback_breaker.is_open:
                    logger.info(f"Using fallback TTS provider: {fallback}")
                    provider = fallback
                    circuit_breaker = fallback_breaker
                    break
            else:
                logger.error("All TTS providers have open circuit breakers")
                return None
        
        def _safe_int(value, default=0):
            try:
                return int(value)
            except (TypeError, ValueError):
                return default

        providers = {
            'openai': lambda: OpenAITTS(
                config.get('OPENAI_API_KEY'),
                config.get('OPENAI_TTS_MODEL', 'tts-1')
            ),
            'elevenlabs': lambda: ElevenLabsTTS(
                config.get('ELEVENLABS_API_KEY')
            ),
            'google': lambda: GoogleTTS(),
            'edge-tts': lambda: EdgeTTSTTS(
                config.get('EDGE_TTS_DEFAULT_VOICE', 'en-US-AriaNeural'),
                _safe_int(config.get('EDGE_TTS_RATE_ADJUST', 0))
            ),
            'xtts': lambda: XTTSTTS(
                config.get('MODELS_PATH', './models/xtts_v2'),
                config.get('VOICE_EMBEDDING_DIR', './voices')
            )
        }
        
        factory = providers.get(provider.lower())
        if factory:
            try:
                instance = circuit_breaker.call(factory)
                return instance
            except Exception as e:
                logger.error(f"Failed to create TTS provider '{provider}': {e}")
                return None
        return None
    
    @staticmethod
    def create_asr(provider: str, config: dict) -> Optional[ASRProvider]:
        """Create ASR provider instance with circuit breaker protection"""
        circuit_breaker = AIProviderFactory._get_or_create_circuit_breaker(
            AIProviderFactory._asr_circuit_breakers, provider
        )
        
        if circuit_breaker.is_open:
            logger.warning(f"ASR provider '{provider}' circuit breaker is OPEN, trying fallback")
            # Try fallback providers
            fallback_providers = ['openai', 'google']
            if provider.lower() in fallback_providers:
                fallback_providers.remove(provider.lower())
            
            for fallback in fallback_providers:
                fallback_breaker = AIProviderFactory._get_or_create_circuit_breaker(
                    AIProviderFactory._asr_circuit_breakers, fallback
                )
                if not fallback_breaker.is_open:
                    logger.info(f"Using fallback ASR provider: {fallback}")
                    provider = fallback
                    circuit_breaker = fallback_breaker
                    break
            else:
                logger.error("All ASR providers have open circuit breakers")
                return None
        
        providers = {
            'openai': lambda: OpenAIASR(config.get('OPENAI_API_KEY')),
            'google': lambda: GoogleASR(),
            'whisper': lambda: WhisperASR(config.get('WHISPER_MODEL_SIZE', 'tiny'))
        }
        
        factory = providers.get(provider.lower())
        if factory:
            try:
                instance = circuit_breaker.call(factory)
                return instance
            except Exception as e:
                logger.error(f"Failed to create ASR provider '{provider}': {e}")
                return None
        return None
    
    @staticmethod
    def get_provider_health() -> Dict[str, Dict[str, Any]]:
        """Get health status of all AI providers"""
        health_status = {
            'llm': {},
            'tts': {},
            'asr': {}
        }
        
        # Check LLM providers
        for provider_name in ['openai', 'google', 'anthropic']:
            breaker = AIProviderFactory._llm_circuit_breakers.get(provider_name)
            if breaker:
                health_status['llm'][provider_name] = {
                    'state': breaker.state.value,
                    'failures': breaker.failures,
                    'is_available': breaker.is_closed
                }
            else:
                health_status['llm'][provider_name] = {
                    'state': 'unknown',
                    'failures': 0,
                    'is_available': True
                }
        
        # Check TTS providers
        for provider_name in ['openai', 'elevenlabs', 'google']:
            breaker = AIProviderFactory._tts_circuit_breakers.get(provider_name)
            if breaker:
                health_status['tts'][provider_name] = {
                    'state': breaker.state.value,
                    'failures': breaker.failures,
                    'is_available': breaker.is_closed
                }
            else:
                health_status['tts'][provider_name] = {
                    'state': 'unknown',
                    'failures': 0,
                    'is_available': True
                }
        
        # Check ASR providers
        for provider_name in ['openai', 'google']:
            breaker = AIProviderFactory._asr_circuit_breakers.get(provider_name)
            if breaker:
                health_status['asr'][provider_name] = {
                    'state': breaker.state.value,
                    'failures': breaker.failures,
                    'is_available': breaker.is_closed
                }
            else:
                health_status['asr'][provider_name] = {
                    'state': 'unknown',
                    'failures': 0,
                    'is_available': True
                }
        
        return health_status
    
    @staticmethod
    def reset_circuit_breaker(provider_type: str, provider_name: str):
        """Manually reset a circuit breaker (admin function)"""
        breakers_dict = None
        if provider_type == 'llm':
            breakers_dict = AIProviderFactory._llm_circuit_breakers
        elif provider_type == 'tts':
            breakers_dict = AIProviderFactory._tts_circuit_breakers
        elif provider_type == 'asr':
            breakers_dict = AIProviderFactory._asr_circuit_breakers
        
        if breakers_dict and provider_name in breakers_dict:
            breaker = breakers_dict[provider_name]
            breaker.state = CircuitBreakerState.CLOSED
            breaker.failures = 0
            breaker.last_failure_time = None
            logger.info(f"Manually reset circuit breaker for {provider_type}:{provider_name}")
