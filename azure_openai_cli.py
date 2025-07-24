#!/usr/bin/env python3
"""
Azure OpenAI CLI - A simple command-line interface to interact with Azure OpenAI
Supports both text questions and image analysis using GPT-4 Vision
"""

import os
import sys
import base64
import mimetypes
import click
from openai import AzureOpenAI
from dotenv import load_dotenv
from PIL import Image
import io

# Load environment variables from .env file
load_dotenv()


class AzureOpenAIClient:
    """Client for interacting with Azure OpenAI"""
    
    def __init__(self):
        """Initialize the Azure OpenAI client"""
        self.client = None
        self.deployment_name = None
        self._setup_client()
    
    def _setup_client(self):
        """Setup the Azure OpenAI client with environment variables"""
        api_key = os.getenv("AZURE_OPENAI_API_KEY")
        endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-01")
        self.deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4")
        
        if not api_key or not endpoint:
            raise ValueError(
                "Missing required environment variables. Please set:\n"
                "- AZURE_OPENAI_API_KEY\n"
                "- AZURE_OPENAI_ENDPOINT\n"
                "- AZURE_OPENAI_DEPLOYMENT_NAME (optional, defaults to 'gpt-4')\n"
                "- AZURE_OPENAI_API_VERSION (optional, defaults to '2024-02-01')"
            )
        
        self.client = AzureOpenAI(
            api_key=api_key,
            api_version=api_version,
            azure_endpoint=endpoint
        )
    
    def _resolve_image_path(self, image_path):
        """
        Resolve image path, checking multiple locations
        
        Args:
            image_path (str): Path to the image file
            
        Returns:
            str: Resolved absolute path to the image
        """
        # If it's already an absolute path and exists, return it
        if os.path.isabs(image_path) and os.path.isfile(image_path):
            return image_path
        
        # Try the path as-is (relative to current directory)
        if os.path.isfile(image_path):
            return os.path.abspath(image_path)
        
        # Try in the images folder
        images_dir = os.path.join(os.path.dirname(__file__), 'images')
        images_path = os.path.join(images_dir, image_path)
        if os.path.isfile(images_path):
            return images_path
        
        # Try in the images folder with common extensions if no extension provided
        if '.' not in os.path.basename(image_path):
            for ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp']:
                test_path = os.path.join(images_dir, f"{image_path}{ext}")
                if os.path.isfile(test_path):
                    return test_path
        
        # If nothing found, return original path for proper error handling
        return image_path
    
    def _encode_image(self, image_path):
        """
        Encode an image file to base64 string
        
        Args:
            image_path (str): Path to the image file
            
        Returns:
            tuple: (base64_string, mime_type)
        """
        try:
            # Resolve the image path
            resolved_path = self._resolve_image_path(image_path)
            
            # Check if file exists
            if not os.path.isfile(resolved_path):
                # Provide helpful error message with suggestions
                images_dir = os.path.join(os.path.dirname(__file__), 'images')
                error_msg = f"Image file not found: {image_path}"
                if os.path.isdir(images_dir):
                    available_images = [f for f in os.listdir(images_dir) 
                                      if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp'))]
                    if available_images:
                        error_msg += f"\n📁 Available images in ./images/: {', '.join(available_images[:5])}"
                        if len(available_images) > 5:
                            error_msg += f" (and {len(available_images) - 5} more)"
                raise FileNotFoundError(error_msg)
            
            # Get MIME type
            mime_type, _ = mimetypes.guess_type(resolved_path)
            if not mime_type or not mime_type.startswith('image/'):
                raise ValueError(f"File is not a valid image: {resolved_path}")
            
            # Validate image and get its info
            try:
                with Image.open(resolved_path) as img:
                    width, height = img.size
                    format_name = img.format
                    # Show relative path for cleaner output
                    display_path = os.path.relpath(resolved_path)
                    click.echo(f"📸 Image loaded: {display_path} ({width}x{height} {format_name})")
            except Exception as e:
                raise ValueError(f"Cannot process image file: {str(e)}")
            
            # Read and encode the image
            with open(resolved_path, "rb") as image_file:
                encoded_string = base64.b64encode(image_file.read()).decode('utf-8')
                
            return encoded_string, mime_type
            
        except Exception as e:
            raise Exception(f"Error processing image: {str(e)}")
    
    def ask_question(self, question, system_message=None, image_path=None):
        """
        Send a question to Azure OpenAI and return the response
        
        Args:
            question (str): The user's question
            system_message (str, optional): System message to set context
            image_path (str, optional): Path to an image file to analyze
            
        Returns:
            str: The AI's response
        """
        messages = []
        
        if system_message:
            messages.append({"role": "system", "content": system_message})
        
        # Prepare user message content
        user_content = []
        
        # Add text content
        if question:
            user_content.append({
                "type": "text",
                "text": question
            })
        
        # Add image content if provided
        if image_path:
            try:
                encoded_image, mime_type = self._encode_image(image_path)
                user_content.append({
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:{mime_type};base64,{encoded_image}"
                    }
                })
            except Exception as e:
                raise Exception(f"Error processing image: {str(e)}")
        
        # If no content, add a default prompt
        if not user_content:
            user_content.append({
                "type": "text", 
                "text": "Please describe what you see in the image."
            })
        
        messages.append({"role": "user", "content": user_content})
        
        try:
            response = self.client.chat.completions.create(
                model=self.deployment_name,
                messages=messages,
                max_tokens=2000,  # Increased for image analysis
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            raise Exception(f"Error calling Azure OpenAI: {str(e)}")


@click.command()
@click.option(
    '--system-message', '-s',
    help='System message to set context for the AI',
    default=None
)
@click.option(
    '--question', '-q',
    help='Question to ask (if not provided, will prompt interactively)',
    default=None
)
@click.option(
    '--image', '--img',
    help='Path to an image file to analyze (supports relative paths and images in ./images/ folder)',
    type=str,
    default=None
)
@click.option(
    '--interactive', '-i',
    is_flag=True,
    help='Start interactive mode for multiple questions',
    default=False
)
def main(system_message, question, image, interactive):
    """
    Azure OpenAI CLI - Ask questions to Azure OpenAI from the command line
    Supports both text and image analysis
    """
    try:
        # Initialize the client
        client = AzureOpenAIClient()
        
        click.echo("🚀 Azure OpenAI CLI initialized successfully!")
        click.echo(f"Using deployment: {client.deployment_name}")
        if image:
            click.echo(f"📸 Image provided: {image}")
        click.echo("-" * 50)
        
        if interactive:
            # Interactive mode
            click.echo("Interactive mode enabled. Type 'quit' or 'exit' to stop.")
            click.echo("💡 Tips:")
            click.echo("  - For image analysis, provide image path when prompted")
            click.echo("  - Type 'none' for image path if you don't want to use an image")
            if system_message:
                click.echo(f"System context: {system_message}")
            click.echo("-" * 50)
            
            while True:
                try:
                    user_question = click.prompt("\n💬 Your question", type=str, default="")
                    
                    if user_question.lower() in ['quit', 'exit', 'q']:
                        click.echo("👋 Goodbye!")
                        break
                    
                    # Ask for image in interactive mode
                    img_path = None
                    img_input = click.prompt("📸 Image path (or 'none')", 
                                           type=str, default="none", show_default=False)
                    
                    if img_input.lower() not in ['none', 'n', '']:
                        if os.path.isfile(img_input):
                            img_path = img_input
                        else:
                            click.echo(f"⚠️  Image file not found: {img_input}")
                            continue
                    
                    # Use default question if none provided but image exists
                    if not user_question and img_path:
                        user_question = "What do you see in this image?"
                    elif not user_question and not img_path:
                        click.echo("⚠️  Please provide either a question or an image.")
                        continue
                    
                    click.echo("\n🤖 Thinking...")
                    response = client.ask_question(user_question, system_message, img_path)
                    
                    click.echo("\n✨ Response:")
                    click.echo(response)
                    click.echo("-" * 50)
                    
                except KeyboardInterrupt:
                    click.echo("\n👋 Goodbye!")
                    break
                except Exception as e:
                    click.echo(f"\n❌ Error: {str(e)}")
        
        else:
            # Single question mode
            
            # Handle case where only image is provided
            if image and not question:
                question = "What do you see in this image? Please provide a detailed description."
            elif not question and not image:
                question = click.prompt("💬 Your question", type=str)
            
            click.echo("\n🤖 Thinking...")
            response = client.ask_question(question, system_message, image)
            
            click.echo("\n✨ Response:")
            click.echo(response)
    
    except ValueError as e:
        click.echo(f"❌ Configuration Error: {str(e)}")
        sys.exit(1)
    except Exception as e:
        click.echo(f"❌ Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
