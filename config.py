# Vulnerable Configuration File

class Config:
    # Vulnerability: Hardcoded secrets
    SECRET_KEY = 'super_secret_key_123'
    DATABASE_URL = 'mysql://admin:password123@vulnerable-db.amazonaws.com:3306/vulnerable_db'
    
    # Vulnerability: AWS credentials in config
    AWS_ACCESS_KEY_ID = 'AKIAIOSFODNN7EXAMPLE'
    AWS_SECRET_ACCESS_KEY = 'wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY'
    AWS_DEFAULT_REGION = 'us-east-1'
    
    # Vulnerability: API keys exposed
    STRIPE_SECRET_KEY = 'sk_test_1234567890abcdef'
    SENDGRID_API_KEY = 'SG.1234567890abcdef'
    
    # Vulnerability: Debug mode enabled
    DEBUG = True
    
    # Vulnerability: Weak session configuration
    SESSION_COOKIE_SECURE = False
    SESSION_COOKIE_HTTPONLY = False
    SESSION_COOKIE_SAMESITE = None
    
    # Vulnerability: Insecure CORS settings
    CORS_ORIGINS = ['*']
    
    # Vulnerability: Weak JWT settings
    JWT_SECRET_KEY = 'jwt_secret_123'
    JWT_ACCESS_TOKEN_EXPIRES = False  # Never expires
