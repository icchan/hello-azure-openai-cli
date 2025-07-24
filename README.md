# Azure OpenAI CLI

A simple command-line interface to interact with Azure OpenAI services. This CLI allows you to ask questions and get responses from Azure OpenAI models directly from your terminal. **Now with image analysis support using GPT-4 Vision!**

> 🤖 **AI-Generated Application**: This application was created using **GitHub Copilot Agent mode** and **Claude Sonnet**, demonstrating the power of AI-assisted development for building complete, production-ready tools.

## Features

- 🚀 Easy setup with environment variables
- 💬 Interactive and single-question modes
- 🖼️ **Image analysis with GPT-4 Vision models**
- 🎯 Customizable system messages for context
- 🔧 Configurable model deployment and API settings
- ✨ Clean, user-friendly interface

## Prerequisites

- Python 3.7 or higher
- An Azure OpenAI resource with a deployed model
- Azure OpenAI API key and endpoint
- **For image analysis: A GPT-4 Vision model deployment**

## Installation

1. Clone or download this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit the `.env` file with your Azure OpenAI credentials:

```env
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4-vision
AZURE_OPENAI_API_VERSION=2024-02-01
```

### Getting Your Azure OpenAI Credentials

1. **API Key**: Found in your Azure OpenAI resource under "Keys and Endpoint"
2. **Endpoint**: The URL to your Azure OpenAI resource (e.g., `https://your-resource-name.openai.azure.com/`)
3. **Deployment Name**: The name you gave to your deployed model in Azure OpenAI Studio
   - For image analysis, use a vision-capable model like `gpt-4-vision`
   - For text-only, you can use `gpt-4`, `gpt-35-turbo`, etc.
4. **API Version**: The API version to use (optional, defaults to `2024-02-01`)

## Usage

### Basic Usage

Ask a single question:
```bash
python azure_openai_cli.py
```

You'll be prompted to enter your question, and the AI will respond.

### Command Line Options

Ask a question directly:
```bash
python azure_openai_cli.py -q "What is the capital of France?"
```

Analyze an image:
```bash
python azure_openai_cli.py --image path/to/your/image.jpg
# or use images from the ./images/ folder:
python azure_openai_cli.py --image chart.png
# or without extension (auto-detection):
python azure_openai_cli.py --image nature
```

Analyze an image with a specific question:
```bash
python azure_openai_cli.py --image photo.png -q "What colors do you see in this image?"
```

Set a system message for context:
```bash
python azure_openai_cli.py -s "You are a helpful Python programming assistant" -q "How do I read a file in Python?"
```

Combine image analysis with system context:
```bash
python azure_openai_cli.py -s "You are an art critic" --image painting.jpg -q "Analyze the artistic style and techniques used"
# or using the images folder:
python azure_openai_cli.py -s "You are a data analyst" --image chart -q "What trends do you see?"
```

### Interactive Mode

Start an interactive session for multiple questions:
```bash
python azure_openai_cli.py -i
```

In interactive mode, you can:
- Ask multiple questions in sequence
- Provide images for analysis when prompted
- Type `quit`, `exit`, or `q` to stop
- Use Ctrl+C to exit

### Help

View all available options:
```bash
python azure_openai_cli.py --help
```

### Command Line Options

Ask a question directly:
```bash
python azure_openai_cli.py -q "What is the capital of France?"
```

## Examples

### Example 1: Simple Question
```bash
$ python azure_openai_cli.py -q "Explain what Python is"
🚀 Azure OpenAI CLI initialized successfully!
Using deployment: gpt-4
--------------------------------------------------

🤖 Thinking...

✨ Response:
Python is a high-level, interpreted programming language known for its simplicity and readability...
```

### Example 2: With System Context
```bash
$ python azure_openai_cli.py -s "You are a poet" -q "Write about the ocean"
🚀 Azure OpenAI CLI initialized successfully!
Using deployment: gpt-4
--------------------------------------------------

🤖 Thinking...

✨ Response:
Beneath the vast and endless sky so blue,
The ocean whispers secrets old and true...
```

### Example 3: Image Analysis
```bash
$ python azure_openai_cli.py --image test_image
🚀 Azure OpenAI CLI initialized successfully!
Using deployment: gpt-4-vision
📸 Image provided: test_image
--------------------------------------------------

📸 Image loaded: images/test_image.png (400x300 PNG)
🤖 Thinking...

✨ Response:
I can see a light blue background with dark blue text that says "Hello Azure OpenAI!", "This is a test image", and "for vision analysis". There are two geometric shapes at the bottom: a red rectangle outline on the left and a green oval outline on the right.
```

### Example 4: Smart Path Resolution
```bash
$ python azure_openai_cli.py --image chart
🚀 Azure OpenAI CLI initialized successfully!
Using deployment: gpt-4-vision
📸 Image provided: chart
--------------------------------------------------

📸 Image loaded: images/chart.png (500x400 PNG)
🤖 Thinking...

✨ Response:
This is a bar chart showing quarterly sales data. I can see four bars representing Q1 through Q4, with different colors (red, blue, green, and orange). The chart shows an upward trend from Q1 to Q4, indicating growing sales throughout the year.
```

### Example 5: Interactive Mode with Images
```bash
$ python azure_openai_cli.py -i
🚀 Azure OpenAI CLI initialized successfully!
Using deployment: gpt-4-vision
--------------------------------------------------
Interactive mode enabled. Type 'quit' or 'exit' to stop.
💡 Tips:
  - For image analysis, provide image path when prompted
  - Type 'none' for image path if you don't want to use an image
  - Images in ./images/ folder can be referenced by name only
--------------------------------------------------

💬 Your question: Describe what you see
📸 Image path (or 'none'): nature

📸 Image loaded: images/nature.png (400x300 PNG)
🤖 Thinking...

✨ Response:
I can see a beautiful day scene with a bright yellow sun in the upper right, white clouds scattered across a light blue sky, and a green landscape below with a brown tree trunk and dark green leafy crown...
--------------------------------------------------

💬 Your question: quit
👋 Goodbye!
```

## 📁 Image Organization

The CLI now supports organized image storage:

- **📂 `./images/` folder**: Store all your images here for easy access
- **🔍 Smart path resolution**: Reference images by name (e.g., `chart` instead of `./images/chart.png`)
- **📸 Auto-extension detection**: No need to specify `.png`, `.jpg` etc.
- **💡 Available images**: The CLI will suggest available images if a file isn't found

### Sample Images Included

The project includes sample images for testing:
- 📊 **`chart.png`**: Bar chart for data analysis testing
- 🌳 **`nature.png`**: Nature scene for general image description
- 📋 **`diagram.png`**: Technical flowchart for diagram analysis
- 🧪 **`test_image.png`**: Basic test image with text and shapes

Create more sample images:
```bash
python create_sample_images.py
```

## Supported Image Formats

The CLI supports common image formats including:
- 📸 **JPEG** (.jpg, .jpeg)
- 📸 **PNG** (.png)
- � **GIF** (.gif)
- 📸 **BMP** (.bmp)
- 📸 **TIFF** (.tiff)
- 📸 **WebP** (.webp)

**Note**: Image files are automatically validated and converted to base64 for Azure OpenAI processing.

## Error Handling

The CLI includes comprehensive error handling for common issues:

- **Missing environment variables**: Clear error message with required variables
- **API connection issues**: Detailed error messages from Azure OpenAI
- **Invalid responses**: Graceful handling of API errors
- **Image processing errors**: Validation and clear error messages for image issues

## Troubleshooting

### Common Issues

1. **"Missing required environment variables"**
   - Ensure your `.env` file exists and contains all required variables
   - Check that your API key and endpoint are correct

2. **"Error calling Azure OpenAI"**
   - Verify your API key is valid and has proper permissions
   - Check that your deployment name matches exactly what's in Azure
   - Ensure your Azure OpenAI resource is active

3. **"DeploymentNotFound" error**
   - Double-check your deployment name in the Azure OpenAI Studio
   - Ensure the model is successfully deployed and not in a failed state

4. **Image-related errors**
   - **"Image file not found"**: Check the file path and ensure the image exists
   - **"File is not a valid image"**: Ensure you're using a supported image format
   - **"Cannot process image file"**: The image file may be corrupted or unsupported

## Security Notes

- Never commit your `.env` file to version control
- Keep your API keys secure and rotate them regularly
- Consider using Azure Key Vault for production deployments

## License

This project is open source and available under the MIT License.
