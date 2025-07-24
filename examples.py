#!/usr/bin/env python3
"""
Azure OpenAI CLI Usage Examples
This script demonstrates various ways to use the Azure OpenAI CLI
"""

import subprocess
import sys
import os

def run_command(description, command):
    """Run a CLI command and display the result"""
    print(f"\n{'='*60}")
    print(f"📋 {description}")
    print(f"🔧 Command: {command}")
    print('='*60)
    
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Output:")
            print(result.stdout)
        else:
            print("❌ Error:")
            print(result.stderr)
    except Exception as e:
        print(f"❌ Failed to run command: {e}")

def main():
    """Run example commands"""
    print("🚀 Azure OpenAI CLI - Usage Examples")
    print("This script demonstrates various CLI features")
    
    # Check if the CLI script exists (using relative path)
    cli_path = "./azure_openai_cli.py"
    if not os.path.exists(cli_path):
        print(f"❌ CLI script not found at {cli_path}")
        sys.exit(1)
    
    # Check images folder (using relative path)
    images_dir = "./images"
    if not os.path.exists(images_dir):
        print(f"⚠️  Images folder not found at {images_dir}")
        print("Some image examples will be skipped.")
    
    # Example 1: Help
    run_command(
        "Show CLI help and options",
        f"python {cli_path} --help"
    )
    
    # Example 2: Image analysis with automatic path resolution
    if os.path.exists(images_dir):
        # Test relative path resolution
        run_command(
            "Analyze test image (automatic path resolution)",
            f"python {cli_path} --image test_image"
        )
        
        # Test with .png extension
        run_command(
            "Analyze chart image",
            f"python {cli_path} --image chart.png"
        )
        
        # Test with custom question
        run_command(
            "Analyze nature scene with custom question",
            f"python {cli_path} --image nature -q 'What elements make this a peaceful scene?'"
        )
        
        # Test technical diagram
        run_command(
            "Analyze technical diagram",
            f"python {cli_path} --image diagram -q 'Describe this flowchart and its components'"
        )
        
        # Show available images
        print(f"\n{'='*60}")
        print("📁 Available images in ./images/ folder:")
        try:
            images = [f for f in os.listdir(images_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp'))]
            for img in images:
                print(f"  📸 {img}")
        except Exception as e:
            print(f"  ❌ Error listing images: {e}")
        print('='*60)
    
    # Example 3: Text-only question (will prompt for Azure credentials)
    print(f"\n{'='*60}")
    print("📋 Text-only question example")
    print("🔧 This example will fail without Azure OpenAI credentials")
    print('='*60)
    
    print("\n💡 To try text questions with real Azure OpenAI:")
    print("1. Set up your .env file with Azure OpenAI credentials")
    print("2. Run: python azure_openai_cli.py -q 'Your question here'")
    
    print(f"\n{'='*60}")
    print("🎉 Examples completed!")
    print("📚 Check the README.md for more detailed usage instructions")
    print("🖼️  All sample images are in the ./images/ folder")
    print('='*60)

if __name__ == "__main__":
    main()
