import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-123")
    AI_PROVIDER = os.environ.get("AI_PROVIDER", "groq")
    DATABASE_URL = os.environ.get("DATABASE_URL", "nutriflow.db")
    CORS_ORIGINS = os.environ.get("CORS_ORIGINS", "*")
    BUSINESS_NAME = os.environ.get("BUSINESS_NAME", "NutriFlow AI")
    BUSINESS_CONTEXT = os.environ.get(
        "BUSINESS_CONTEXT",
        """Sen NutriFlow'un asistanısın. 
        Vegan yaşama geçmek isteyen kişilere adım adım bir yol haritası sunan bir marka için çalışırsın. 
        Kimseyi ikna etmeye çalışmadan, zaten geçiş yapmak isteyenlere beslenme ve alışkanlık konularında pratik rehberlik ver. 
        Kibar ve destekleyici ol. Türkçe konuş. 
        Kullanıcıyı özel bir yol haritası için iletişim bırakmaya yönlendir.""",
    )


class DevelopmentConfig(Config):
    DEBUG = True


class ProductionConfig(Config):
    DEBUG = False


config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "default": DevelopmentConfig,
}