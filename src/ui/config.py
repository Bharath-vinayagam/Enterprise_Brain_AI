"""
Frontend Configuration
Customize these settings to match your company branding
"""

# ============================================
# BRANDING
# ============================================

APP_NAME = "Enterprise Brain AI"
APP_TAGLINE = "Your Intelligent AWS Documentation Assistant"
APP_VERSION = "2.0.0"
COMPANY_NAME = "Your Company Name"

# Emoji or URL to logo
APP_ICON = "🧠"
# If using image: APP_ICON = "https://your-domain.com/logo.png"


# ============================================
# COLOR THEME
# ============================================

# Primary gradient colors
PRIMARY_COLOR_1 = "#667eea"  # Purple-Blue
PRIMARY_COLOR_2 = "#764ba2"  # Deep Purple

# Alternative themes (uncomment to use):

# Blue Theme
# PRIMARY_COLOR_1 = "#4facfe"
# PRIMARY_COLOR_2 = "#00f2fe"

# Green Theme
# PRIMARY_COLOR_1 = "#43e97b"
# PRIMARY_COLOR_2 = "#38f9d7"

# Orange Theme
# PRIMARY_COLOR_1 = "#fa709a"
# PRIMARY_COLOR_2 = "#fee140"

# Dark Professional
# PRIMARY_COLOR_1 = "#2c3e50"
# PRIMARY_COLOR_2 = "#3498db"


# ============================================
# AWS SERVICES
# ============================================

AWS_SERVICES = [
    "All Services",
    "S3",
    "EC2",
    "Lambda",
    "IAM",
    "Bedrock",
    "VPC",
    "RDS",
    "DynamoDB",
    "SageMaker",
    "Well-Architected",
    # Add more services as needed
]


# ============================================
# EXAMPLE QUESTIONS
# ============================================

EXAMPLE_QUESTIONS = [
    "How do I configure S3 bucket versioning?",
    "What are IAM best practices for production environments?",
    "Explain Lambda cold starts and how to minimize them",
    "What is the difference between EC2 and Lambda?",
    "How do I set up VPC peering?",
    "What are the pillars of the Well-Architected Framework?",
]


# ============================================
# KNOWLEDGE BASE INFO
# ============================================

KNOWLEDGE_BASE_SOURCES = [
    {
        "icon": "📘",
        "name": "AWS Well-Architected Framework",
        "description": "Best practices for building secure, high-performing, resilient, and efficient infrastructure."
    },
    {
        "icon": "📙",
        "name": "Service User Guides",
        "description": "Comprehensive documentation for S3, EC2, Lambda, IAM, Bedrock, VPC, RDS, and more."
    },
    {
        "icon": "📗",
        "name": "Security Best Practices",
        "description": "AWS security guidelines and recommendations for protecting your cloud resources."
    },
    {
        "icon": "📕",
        "name": "Cloud Adoption Framework",
        "description": "Guidance for organizations moving to the cloud with AWS."
    },
]


# ============================================
# SERVICE CATEGORIES
# ============================================

SERVICE_CATEGORIES = {
    "Core Services": {
        "icon": "☁️",
        "services": ["S3", "EC2", "VPC", "IAM"],
        "description": "Foundational AWS services for compute, storage, networking, and security."
    },
    "Serverless": {
        "icon": "⚡",
        "services": ["Lambda", "Bedrock"],
        "description": "Modern serverless computing and AI/ML services for scalable applications."
    },
    "Databases": {
        "icon": "🗄️",
        "services": ["RDS", "DynamoDB"],
        "description": "Managed database solutions for relational and NoSQL workloads."
    },
}


# ============================================
# SYSTEM INFO
# ============================================

SYSTEM_INFO = {
    "Model": "Gemini 3.1",
    "Embeddings": "BGE Base",
    "Vector DB": "ChromaDB",
    "Search": "Hybrid + Rerank",
}


# ============================================
# UI SETTINGS
# ============================================

# Layout
SIDEBAR_STATE = "expanded"  # "expanded" or "collapsed"
LAYOUT = "wide"  # "wide" or "centered"

# Chat
SHOW_TIMESTAMPS = True
ENABLE_EXPORT = True
MAX_RECENT_ACTIVITY = 10

# Analytics
SHOW_AVG_RESPONSE_LENGTH = True
SHOW_RECENT_ACTIVITY = True
