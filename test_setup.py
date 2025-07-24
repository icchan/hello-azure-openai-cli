#!/usr/bin/env python3
"""
Test script to validate Azure OpenAI CLI setup
"""

import os
import sys
from dotenv import load_dotenv

def test_environment():
    """Test if all required environment variables are set"""
    print("🧪 Testing Azure OpenAI CLI setup...")
    print("-" * 40)
    
    # Load environment variables
    load_dotenv()
    
    # Required variables
    required_vars = [
        "AZURE_OPENAI_API_KEY",
        "AZURE_OPENAI_ENDPOINT",
    ]
    
    # Optional variables
    optional_vars = [
        "AZURE_OPENAI_DEPLOYMENT_NAME",
        "AZURE_OPENAI_API_VERSION"
    ]
    
    missing_vars = []
    
    print("📋 Checking required environment variables:")
    for var in required_vars:
        value = os.getenv(var)
        if value:
            # Don't print the full API key for security
            if "KEY" in var:
                display_value = f"{value[:8]}..." if len(value) > 8 else "***"
            else:
                display_value = value
            print(f"  ✅ {var}: {display_value}")
        else:
            print(f"  ❌ {var}: Not set")
            missing_vars.append(var)
    
    print("\n📋 Checking optional environment variables:")
    for var in optional_vars:
        value = os.getenv(var)
        if value:
            print(f"  ✅ {var}: {value}")
        else:
            default_values = {
                "AZURE_OPENAI_DEPLOYMENT_NAME": "gpt-4",
                "AZURE_OPENAI_API_VERSION": "2024-02-01"
            }
            default = default_values.get(var, "Not set")
            print(f"  ⚠️  {var}: Not set (will use default: {default})")
    
    print("\n" + "-" * 40)
    
    if missing_vars:
        print("❌ Setup incomplete!")
        print(f"Missing required variables: {', '.join(missing_vars)}")
        print("\n🔧 To fix this:")
        print("1. Copy .env.example to .env")
        print("2. Fill in your Azure OpenAI credentials")
        print("3. Run this test again")
        return False
    else:
        print("✅ All required environment variables are set!")
        print("\n🚀 You can now run the CLI:")
        print("  python azure_openai_cli.py --help")
        print("  python azure_openai_cli.py -q 'Hello, how are you?'")
        print("  python azure_openai_cli.py -i")
        return True

def test_imports():
    """Test if all required packages are installed"""
    print("\n🧪 Testing package imports...")
    print("-" * 40)
    
    packages = [
        ("openai", "Azure OpenAI SDK"),
        ("click", "CLI framework"),
        ("dotenv", "Environment variable loader")
    ]
    
    all_good = True
    
    for package, description in packages:
        try:
            __import__(package)
            print(f"  ✅ {package}: {description}")
        except ImportError:
            print(f"  ❌ {package}: {description} - Not installed")
            all_good = False
    
    print("-" * 40)
    
    if not all_good:
        print("❌ Some packages are missing!")
        print("\n🔧 To fix this, run:")
        print("  pip install -r requirements.txt")
        return False
    else:
        print("✅ All required packages are installed!")
        return True

if __name__ == "__main__":
    print("Azure OpenAI CLI - Setup Test")
    print("=" * 40)
    
    imports_ok = test_imports()
    env_ok = test_environment()
    
    print("\n" + "=" * 40)
    if imports_ok and env_ok:
        print("🎉 Setup complete! Your Azure OpenAI CLI is ready to use.")
        sys.exit(0)
    else:
        print("❌ Setup incomplete. Please address the issues above.")
        sys.exit(1)
