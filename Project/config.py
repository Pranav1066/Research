"""
Configuration management for Research Intelligence System
"""
import os
from pathlib import Path
from typing import List, Dict, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Central configuration class for Research Intelligence System"""

    # Application Settings
    APP_NAME = os.getenv("APP_NAME", "Research Intelligence System")
    APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
    ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

    # API Keys
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

    # Server Configuration
    WEB_PORT = int(os.getenv("WEB_PORT", "8503"))
    API_PORT = int(os.getenv("API_PORT", "8003"))
    CLI_ENABLED = os.getenv("CLI_ENABLED", "true").lower() == "true"

    # AI Model Configuration
    AI_MODEL = os.getenv("AI_MODEL", "gemini-2.5-flash-lite")
    AI_TEMPERATURE = float(os.getenv("AI_TEMPERATURE", "0.7"))
    AI_MAX_TOKENS = int(os.getenv("AI_MAX_TOKENS", "8000"))

    # Database Configuration
    BASE_DIR = Path(__file__).parent
    DATABASE_PATH = os.getenv("DATABASE_PATH", str(BASE_DIR / "research_intelligence.db"))
    ENABLE_DATABASE_LOGGING = os.getenv("ENABLE_DATABASE_LOGGING", "true").lower() == "true"

    # Logging Configuration
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = os.getenv("LOG_FILE", str(BASE_DIR / "logs" / "research_intelligence.log"))
    LOG_MAX_SIZE_MB = int(os.getenv("LOG_MAX_SIZE_MB", "50"))
    LOG_BACKUP_COUNT = int(os.getenv("LOG_BACKUP_COUNT", "5"))

    # Research Metrics Targets
    TARGET_H_INDEX = int(os.getenv("TARGET_H_INDEX", "20"))
    TARGET_CITATIONS_PER_YEAR = int(os.getenv("TARGET_CITATIONS_PER_YEAR", "100"))
    TARGET_COLLABORATION_SCORE = float(os.getenv("TARGET_COLLABORATION_SCORE", "0.7"))
    TARGET_GRANT_SUCCESS_RATE = float(os.getenv("TARGET_GRANT_SUCCESS_RATE", "0.3"))
    TARGET_PUBLICATIONS_PER_YEAR = int(os.getenv("TARGET_PUBLICATIONS_PER_YEAR", "5"))

    # Alert Thresholds
    LOW_CITATION_THRESHOLD = int(os.getenv("LOW_CITATION_THRESHOLD", "10"))
    HIGH_IMPACT_THRESHOLD = int(os.getenv("HIGH_IMPACT_THRESHOLD", "50"))
    GRANT_DEADLINE_DAYS = int(os.getenv("GRANT_DEADLINE_DAYS", "30"))
    COLLABORATION_OPPORTUNITY_SCORE = float(os.getenv("COLLABORATION_OPPORTUNITY_SCORE", "0.6"))

    # Research Domains
    DEFAULT_RESEARCH_DOMAINS = [
        domain.strip()
        for domain in os.getenv(
            "DEFAULT_RESEARCH_DOMAINS",
            "Computer Science,Biology,Physics,Chemistry,Medicine,Engineering,Mathematics,Social Sciences"
        ).split(",")
    ]

    # Publication Venues
    TOP_TIER_JOURNALS = [
        journal.strip()
        for journal in os.getenv(
            "TOP_TIER_JOURNALS",
            "Nature,Science,Cell,PNAS,Lancet"
        ).split(",")
    ]

    TOP_TIER_CONFERENCES = [
        conf.strip()
        for conf in os.getenv(
            "TOP_TIER_CONFERENCES",
            "NeurIPS,ICML,CVPR,ICCV,ACL"
        ).split(",")
    ]

    # Collaboration Settings
    MIN_COLLABORATION_STRENGTH = float(os.getenv("MIN_COLLABORATION_STRENGTH", "0.5"))
    MAX_COLLABORATION_RECOMMENDATIONS = int(os.getenv("MAX_COLLABORATION_RECOMMENDATIONS", "10"))

    # Grant Settings
    MIN_GRANT_MATCH_SCORE = float(os.getenv("MIN_GRANT_MATCH_SCORE", "0.6"))
    MAX_GRANT_RECOMMENDATIONS = int(os.getenv("MAX_GRANT_RECOMMENDATIONS", "15"))

    # Cache Settings
    ENABLE_CACHING = os.getenv("ENABLE_CACHING", "true").lower() == "true"
    CACHE_TTL_SECONDS = int(os.getenv("CACHE_TTL_SECONDS", "3600"))

    # Rate Limiting
    API_RATE_LIMIT_PER_MINUTE = int(os.getenv("API_RATE_LIMIT_PER_MINUTE", "60"))
    WEB_SESSION_TIMEOUT_MINUTES = int(os.getenv("WEB_SESSION_TIMEOUT_MINUTES", "30"))

    # Feature Flags
    ENABLE_CITATION_NETWORK_ANALYSIS = os.getenv("ENABLE_CITATION_NETWORK_ANALYSIS", "true").lower() == "true"
    ENABLE_TREND_PREDICTION = os.getenv("ENABLE_TREND_PREDICTION", "true").lower() == "true"
    ENABLE_COLLABORATION_DISCOVERY = os.getenv("ENABLE_COLLABORATION_DISCOVERY", "true").lower() == "true"
    ENABLE_GRANT_MATCHING = os.getenv("ENABLE_GRANT_MATCHING", "true").lower() == "true"
    ENABLE_IMPACT_PREDICTION = os.getenv("ENABLE_IMPACT_PREDICTION", "true").lower() == "true"

    @classmethod
    def get_config_summary(cls) -> Dict[str, Any]:
        """Get a summary of current configuration"""
        return {
            "app_name": cls.APP_NAME,
            "version": cls.APP_VERSION,
            "environment": cls.ENVIRONMENT,
            "web_port": cls.WEB_PORT,
            "api_port": cls.API_PORT,
            "ai_model": cls.AI_MODEL,
            "database_path": cls.DATABASE_PATH,
            "log_level": cls.LOG_LEVEL,
            "research_domains": len(cls.DEFAULT_RESEARCH_DOMAINS),
            "features_enabled": {
                "citation_network": cls.ENABLE_CITATION_NETWORK_ANALYSIS,
                "trend_prediction": cls.ENABLE_TREND_PREDICTION,
                "collaboration_discovery": cls.ENABLE_COLLABORATION_DISCOVERY,
                "grant_matching": cls.ENABLE_GRANT_MATCHING,
                "impact_prediction": cls.ENABLE_IMPACT_PREDICTION
            }
        }

    @classmethod
    def validate_config(cls) -> List[str]:
        """Validate configuration and return list of issues"""
        issues = []

        if not cls.GEMINI_API_KEY:
            issues.append("GEMINI_API_KEY is not set")

        if cls.WEB_PORT == cls.API_PORT:
            issues.append("WEB_PORT and API_PORT must be different")

        if cls.WEB_PORT < 1024 or cls.WEB_PORT > 65535:
            issues.append(f"WEB_PORT {cls.WEB_PORT} is out of valid range (1024-65535)")

        if cls.API_PORT < 1024 or cls.API_PORT > 65535:
            issues.append(f"API_PORT {cls.API_PORT} is out of valid range (1024-65535)")

        if cls.AI_TEMPERATURE < 0 or cls.AI_TEMPERATURE > 1:
            issues.append(f"AI_TEMPERATURE {cls.AI_TEMPERATURE} should be between 0 and 1")

        if cls.TARGET_COLLABORATION_SCORE < 0 or cls.TARGET_COLLABORATION_SCORE > 1:
            issues.append("TARGET_COLLABORATION_SCORE should be between 0 and 1")

        if cls.TARGET_GRANT_SUCCESS_RATE < 0 or cls.TARGET_GRANT_SUCCESS_RATE > 1:
            issues.append("TARGET_GRANT_SUCCESS_RATE should be between 0 and 1")

        # Ensure logs directory exists
        log_dir = Path(cls.LOG_FILE).parent
        if not log_dir.exists():
            log_dir.mkdir(parents=True, exist_ok=True)

        return issues


# Global config instance
config = Config()
