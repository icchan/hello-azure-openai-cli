# Sample Images

This folder contains sample images for testing the Azure OpenAI CLI image analysis features.

## Available Images

### 📊 `chart.png`
- **Type**: Bar chart
- **Description**: Quarterly sales data visualization
- **Use case**: Test data analysis and chart interpretation
- **Size**: 500x400 pixels

### 🌳 `nature.png`
- **Type**: Nature scene
- **Description**: Simple landscape with sun, clouds, tree, and grass
- **Use case**: Test general image description and scene analysis
- **Size**: 400x300 pixels

### 📋 `diagram.png`
- **Type**: Technical flowchart
- **Description**: Process flow diagram with input, process, decision, and output steps
- **Use case**: Test technical diagram interpretation and workflow analysis
- **Size**: 450x350 pixels

### 🧪 `test_image.png`
- **Type**: Test image
- **Description**: Basic test image with text and geometric shapes
- **Use case**: Basic functionality testing and shape recognition
- **Size**: 400x300 pixels

## Usage Examples

Reference these images in the CLI using just their names (without path):

```bash
# Analyze chart
python azure_openai_cli.py --image chart

# Analyze nature scene
python azure_openai_cli.py --image nature -q "What makes this peaceful?"

# Analyze technical diagram
python azure_openai_cli.py --image diagram -q "Explain this process flow"

# Basic test
python azure_openai_cli.py --image test_image
```

## Creating New Images

Add your own images to this folder and reference them by name in the CLI. The CLI supports:
- PNG, JPEG, GIF, BMP, TIFF, WebP formats
- Automatic path resolution
- Extension auto-detection

To create more sample images, run:
```bash
python create_sample_images.py
```
