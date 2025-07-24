#!/usr/bin/env python3
"""
Azure OpenAI CLI - A simple command-line interface to interact with Azure OpenAI
"""

import os
import sys
import click
from openai import AzureOpenAI
from dotenv import load_dotenv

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
    
    def ask_question(self, question, system_message=None):
        """
        Send a question to Azure OpenAI and return the response
        
        Args:
            question (str): The user's question
            system_message (str, optional): System message to set context
            
        Returns:
            str: The AI's response
        """
        messages = []
        
        if system_message:
            messages.append({"role": "system", "content": system_message})
        
        messages.append({"role": "user", "content": question})
        
        try:
            response = self.client.chat.completions.create(
                model=self.deployment_name,
                messages=messages,
                max_tokens=1000,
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
    '--interactive', '-i',
    is_flag=True,
    help='Start interactive mode for multiple questions',
    default=False
)
def main(system_message, question, interactive):
    """
    Azure OpenAI CLI - Ask questions to Azure OpenAI from the command line
    """
    try:
        # Initialize the client
        client = AzureOpenAIClient()
        
        click.echo("🚀 Azure OpenAI CLI initialized successfully!")
        click.echo(f"Using deployment: {client.deployment_name}")
        click.echo("-" * 50)
        
        if interactive:
            # Interactive mode
            click.echo("Interactive mode enabled. Type 'quit' or 'exit' to stop.")
            if system_message:
                click.echo(f"System context: {system_message}")
            click.echo("-" * 50)
            
            while True:
                try:
                    user_question = click.prompt("\n💬 Your question", type=str)
                    
                    if user_question.lower() in ['quit', 'exit', 'q']:
                        click.echo("👋 Goodbye!")
                        break
                    
                    click.echo("\n🤖 Thinking...")
                    response = client.ask_question(user_question, system_message)
                    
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
            if not question:
                question = click.prompt("💬 Your question", type=str)
            
            click.echo("\n🤖 Thinking...")
            response = client.ask_question(question, system_message)
            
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
