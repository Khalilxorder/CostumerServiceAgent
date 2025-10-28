"""
Configuration Management for SecureVoice AI
Loads settings from environment variables with secure defaults
"""
import os
from typing import Optional
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
env_path = Path('.') / '.env'
if env_path.exists():
    load_dotenv(env_path)


class Config:
    """Base configuration with secure defaults"""
    
    # Application Settings
    FLASK_ENV = os.environ.get('FLASK_ENV', 'development')
    DEBUG = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    SECRET_KEY = os.environ.get('SECRET_KEY')
    
    if not SECRET_KEY:
        if FLASK_ENV == 'production':
            raise RuntimeError("SECRET_KEY must be set in production environment")
        SECRET_KEY = 'dev-secret-key-change-in-production'
    
    # Database Configuration
    # Use absolute path for SQLite to avoid Flask application context issues
    import os
    basedir = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        f'sqlite:///{os.path.join(basedir, "instance", "securevoice.db")}'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_size': int(os.environ.get('DB_POOL_SIZE', 10)),
        'pool_recycle': int(os.environ.get('DB_POOL_RECYCLE', 3600)),
        'pool_pre_ping': True
    }
    
    # Redis Configuration
    REDIS_URL = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')
    
    # Twilio Configuration
    TWILIO_ACCOUNT_SID = os.environ.get('TWILIO_ACCOUNT_SID')
    TWILIO_AUTH_TOKEN = os.environ.get('TWILIO_AUTH_TOKEN')
    TWILIO_PHONE_NUMBER = os.environ.get('TWILIO_PHONE_NUMBER')
    TWILIO_WEBHOOK_URL = os.environ.get('TWILIO_WEBHOOK_URL')
    
    # OpenAI Configuration
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    OPENAI_ORG_ID = os.environ.get('OPENAI_ORG_ID')
    OPENAI_DEFAULT_MODEL = os.environ.get('OPENAI_DEFAULT_MODEL', 'gpt-4.1-mini')
    
    # Google (Gemini) Configuration
    GOOGLE_API_KEY = os.environ.get('GOOGLE_API_KEY')
    GOOGLE_DEFAULT_MODEL = os.environ.get('GOOGLE_DEFAULT_MODEL', 'gemini-1.5-flash')
    
    # Anthropic Configuration
    ANTHROPIC_API_KEY = os.environ.get('ANTHROPIC_API_KEY')
    ANTHROPIC_DEFAULT_MODEL = os.environ.get('ANTHROPIC_DEFAULT_MODEL', 'claude-3-sonnet-20240229')
    
    # ElevenLabs Configuration
    ELEVENLABS_API_KEY = os.environ.get('ELEVENLABS_API_KEY')
    ELEVENLABS_DEFAULT_VOICE = os.environ.get('ELEVENLABS_DEFAULT_VOICE', 'Rachel')
    
    # Edge TTS (Microsoft) Configuration
    EDGE_TTS_DEFAULT_VOICE = os.environ.get('EDGE_TTS_DEFAULT_VOICE', 'en-US-AriaNeural')
    EDGE_TTS_RATE_ADJUST = os.environ.get('EDGE_TTS_RATE_ADJUST', '0')
    
    # AI Mode Configuration
    AI_MODE = os.environ.get('AI_MODE', 'simple')  # 'simple' or 'advanced'
    
    # Provider Selection (for simple mode)
    LLM_PROVIDER = os.environ.get('LLM_PROVIDER', 'openai')  # 'openai', 'google', 'anthropic'
    TTS_PROVIDER = os.environ.get('TTS_PROVIDER', 'openai')  # 'openai', 'google', 'elevenlabs', 'edge-tts', 'xtts'
    ASR_PROVIDER = os.environ.get('ASR_PROVIDER', 'openai')  # 'openai', 'google', 'whisper'
    
    # AI Model Configuration (advanced mode)
    MODELS_PATH = Path(os.environ.get('MODELS_PATH', './models'))
    WHISPER_MODEL_SIZE = os.environ.get('WHISPER_MODEL_SIZE', 'tiny')
    LOCAL_LLM_MODEL = os.environ.get('LOCAL_LLM_MODEL', 'qwen2-1_5b')
    LOCAL_TTS_ENGINE = os.environ.get('LOCAL_TTS_ENGINE', 'piper')
    
    # Security & Encryption
    ENCRYPTION_KEY = os.environ.get('ENCRYPTION_KEY')
    if not ENCRYPTION_KEY and FLASK_ENV == 'production':
        raise RuntimeError("ENCRYPTION_KEY must be set in production")
    
    # JWT Configuration
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', SECRET_KEY)
    # Use timedelta objects for JWT expiration (required by flask-jwt-extended)
    from datetime import timedelta
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)  # 1 hour
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=30)  # 30 days
    JWT_ALGORITHM = 'HS256'  # Explicitly set algorithm
    
    # CORS Configuration
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS', 'http://localhost:3000').split(',')
    
    # Rate Limiting
    RATELIMIT_STORAGE_URL = os.environ.get('RATE_LIMIT_STORAGE_URL', REDIS_URL)
    RATELIMIT_DEFAULT = os.environ.get('RATE_LIMIT_DEFAULT', '200 per day, 50 per hour')
    
    # File Upload
    UPLOAD_FOLDER = Path(os.environ.get('UPLOAD_FOLDER', './data/uploads'))
    MAX_CONTENT_LENGTH = int(os.environ.get('MAX_CONTENT_LENGTH', 52428800))  # 50MB
    
    # AWS S3 (optional)
    AWS_ACCESS_KEY_ID = os.environ.get('AWS_ACCESS_KEY_ID')
    AWS_SECRET_ACCESS_KEY = os.environ.get('AWS_SECRET_ACCESS_KEY')
    AWS_S3_BUCKET = os.environ.get('AWS_S3_BUCKET')
    AWS_S3_REGION = os.environ.get('AWS_S3_REGION', 'us-east-1')
    
    # Monitoring
    SENTRY_DSN = os.environ.get('SENTRY_DSN')
    SENTRY_ENVIRONMENT = os.environ.get('SENTRY_ENVIRONMENT', FLASK_ENV)
    SENTRY_TRACES_SAMPLE_RATE = float(os.environ.get('SENTRY_TRACES_SAMPLE_RATE', 0.1))
    
    # Logging
    LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')
    LOG_FORMAT = os.environ.get('LOG_FORMAT', 'standard')
    LOG_FILE = os.environ.get('LOG_FILE', './logs/securevoice.log')
    
    # Email Configuration
    SMTP_HOST = os.environ.get('SMTP_HOST')
    SMTP_PORT = int(os.environ.get('SMTP_PORT', 587))
    SMTP_USERNAME = os.environ.get('SMTP_USERNAME')
    SMTP_PASSWORD = os.environ.get('SMTP_PASSWORD')
    SMTP_FROM = os.environ.get('SMTP_FROM', 'noreply@securevoice.ai')
    SMTP_USE_TLS = os.environ.get('SMTP_USE_TLS', 'True').lower() == 'true'
    
    # Compliance
    DNC_LIST_PATH = Path(os.environ.get('DNC_LIST_PATH', './data/dnc_list.txt'))
    CONSENT_REQUIRED = os.environ.get('CONSENT_REQUIRED', 'True').lower() == 'true'
    RECORD_RETENTION_DAYS = int(os.environ.get('RECORD_RETENTION_DAYS', 90))
    
    # Cache Configuration
    CACHE_TYPE = os.environ.get('CACHE_TYPE', 'redis')
    CACHE_REDIS_URL = os.environ.get('CACHE_REDIS_URL', REDIS_URL)
    CACHE_DEFAULT_TIMEOUT = int(os.environ.get('CACHE_DEFAULT_TIMEOUT', 300))
    
    # WebSocket Configuration
    SOCKETIO_MESSAGE_QUEUE = os.environ.get('SOCKETIO_MESSAGE_QUEUE', REDIS_URL)
    SOCKETIO_PING_TIMEOUT = int(os.environ.get('SOCKETIO_PING_TIMEOUT', 60))
    SOCKETIO_PING_INTERVAL = int(os.environ.get('SOCKETIO_PING_INTERVAL', 25))
    
    # CPS Throttling
    DEFAULT_CPS_LIMIT = float(os.environ.get('DEFAULT_CPS_LIMIT', 1.0))
    MAX_CPS_LIMIT = float(os.environ.get('MAX_CPS_LIMIT', 10.0))
    
    # Feature Flags
    ENABLE_VOICE_CLONING = os.environ.get('ENABLE_VOICE_CLONING', 'True').lower() == 'true'
    ENABLE_PDF_PARSING = os.environ.get('ENABLE_PDF_PARSING', 'True').lower() == 'true'
    ENABLE_PROPERTY_PORTFOLIO = os.environ.get('ENABLE_PROPERTY_PORTFOLIO', 'True').lower() == 'true'
    ENABLE_WEBHOOKS = os.environ.get('ENABLE_WEBHOOKS', 'True').lower() == 'true'
    ENABLE_API_DOCS = os.environ.get('ENABLE_API_DOCS', 'True').lower() == 'true'
    
    @classmethod
    def validate(cls):
        """Validate required configuration in production"""
        if cls.FLASK_ENV == 'production':
            required = {
                'SECRET_KEY': cls.SECRET_KEY,
                'ENCRYPTION_KEY': cls.ENCRYPTION_KEY,
            }
            
            missing = [key for key, value in required.items() if not value]
            if missing:
                raise RuntimeError(f"Missing required config in production: {', '.join(missing)}")
            
            # Warn about recommended settings
            if cls.DEBUG:
                print("⚠️  WARNING: DEBUG is enabled in production!")
            
            if 'sqlite' in cls.SQLALCHEMY_DATABASE_URI.lower():
                print("⚠️  WARNING: Using SQLite in production is not recommended!")
        
        return True


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False


# Configuration dictionary
config_by_name = {
    'development': DevelopmentConfig,
    'testing': TestingConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}


def get_config(env_name: Optional[str] = None) -> Config:
    """Get configuration based on environment name"""
    if env_name is None:
        env_name = os.environ.get('FLASK_ENV', 'development')
    
    config_class = config_by_name.get(env_name, DevelopmentConfig)
    config_class.validate()
    
    return config_class


# Export default config
config = get_config()
