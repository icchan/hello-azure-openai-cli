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
        ("dotenv", "Environment variable loader"),
        ("PIL", "Python Imaging Library (Pillow)")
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

def test_image_support():
    """Test if image processing works correctly"""
    print("\n🧪 Testing image processing capabilities...")
    print("-" * 40)
    
    import os  # Add this import at the top of the function
    images_dir = "images"
    
    try:
        from PIL import Image
        
        # Check if images directory exists
        if os.path.exists(images_dir):
            print(f"  ✅ Images directory found: ./{images_dir}/")
            
            # List available images
            images = [f for f in os.listdir(images_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp'))]
            if images:
                print(f"  📸 Found {len(images)} image(s): {', '.join(images[:3])}{' ...' if len(images) > 3 else ''}")
                
                # Test with the first available image
                test_image = os.path.join(images_dir, images[0])
                try:
                    with Image.open(test_image) as img:
                        width, height = img.size
                        format_name = img.format
                        print(f"  ✅ Test image processed: {images[0]} ({width}x{height} {format_name})")
                        
                        # Test base64 encoding
                        import base64
                        with open(test_image, "rb") as f:
                            encoded = base64.b64encode(f.read()).decode('utf-8')
                        print(f"  ✅ Image encoding works (length: {len(encoded)} chars)")
                        
                except Exception as e:
                    print(f"  ❌ Error processing image: {e}")
                    return False
            else:
                print(f"  ⚠️  No images found in {images_dir}/")
                print("  💡 Run: python create_sample_images.py to create sample images")
        else:
            print(f"  ⚠️  Images directory not found: ./{images_dir}/")
            print("  💡 Create it with: mkdir images && python create_sample_images.py")
        
        print("  ✅ Image processing libraries are working!")
        return True
        
    except Exception as e:
        print(f"  ❌ Image processing error: {e}")
        return False

if __name__ == "__main__":
    print("Azure OpenAI CLI - Setup Test")
    print("=" * 40)
    
    imports_ok = test_imports()
    env_ok = test_environment()
    image_ok = test_image_support()
    
    print("\n" + "=" * 40)
    if imports_ok and env_ok and image_ok:
        print("🎉 Setup complete! Your Azure OpenAI CLI with image support is ready to use.")
        print("\n💡 Quick start:")
        print("  • Text questions: python azure_openai_cli.py -q 'Your question'")
        print("  • Image analysis: python azure_openai_cli.py --image path/to/image.jpg")
        print("  • Interactive mode: python azure_openai_cli.py -i")
        sys.exit(0)
    else:
        print("❌ Setup incomplete. Please address the issues above.")
        sys.exit(1)
