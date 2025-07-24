# Azure OpenAI CLI

A simple command-line interface to interact with Azure OpenAI services. This CLI allows you to ask questions and get responses from Azure OpenAI models directly from your terminal.

## Features

- 🚀 Easy setup with environment variables
- 💬 Interactive and single-question modes
- 🎯 Customizable system messages for context
- 🔧 Configurable model deployment and API settings
- ✨ Clean, user-friendly interface

## Prerequisites

- Python 3.7 or higher
- An Azure OpenAI resource with a deployed model
- Azure OpenAI API key and endpoint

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
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4
AZURE_OPENAI_API_VERSION=2024-02-01
```

### Getting Your Azure OpenAI Credentials

1. **API Key**: Found in your Azure OpenAI resource under "Keys and Endpoint"
2. **Endpoint**: The URL to your Azure OpenAI resource (e.g., `https://your-resource-name.openai.azure.com/`)
3. **Deployment Name**: The name you gave to your deployed model in Azure OpenAI Studio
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

Set a system message for context:
```bash
python azure_openai_cli.py -s "You are a helpful Python programming assistant" -q "How do I read a file in Python?"
```

### Interactive Mode

Start an interactive session for multiple questions:
```bash
python azure_openai_cli.py -i
```

In interactive mode, you can:
- Ask multiple questions in sequence
- Type `quit`, `exit`, or `q` to stop
- Use Ctrl+C to exit

### Help

View all available options:
```bash
python azure_openai_cli.py --help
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

### Example 3: Interactive Mode
```bash
$ python azure_openai_cli.py -i
🚀 Azure OpenAI CLI initialized successfully!
Using deployment: gpt-4
--------------------------------------------------
Interactive mode enabled. Type 'quit' or 'exit' to stop.
--------------------------------------------------

💬 Your question: What is machine learning?

🤖 Thinking...

✨ Response:
Machine learning is a subset of artificial intelligence (AI) that focuses on...
--------------------------------------------------

💬 Your question: quit
👋 Goodbye!
```

## Error Handling

The CLI includes comprehensive error handling for common issues:

- **Missing environment variables**: Clear error message with required variables
- **API connection issues**: Detailed error messages from Azure OpenAI
- **Invalid responses**: Graceful handling of API errors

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

## Security Notes

- Never commit your `.env` file to version control
- Keep your API keys secure and rotate them regularly
- Consider using Azure Key Vault for production deployments

## License

This project is open source and available under the MIT License.
