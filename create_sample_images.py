#!/usr/bin/env python3
"""
Script to create sample images for testing the Azure OpenAI CLI
"""

from PIL import Image, ImageDraw
import os

def create_sample_images():
    """Create sample images in the images directory"""
    images_dir = os.path.join(os.path.dirname(__file__), 'images')
    
    # Create a chart/diagram image
    img = Image.new('RGB', (500, 400), color='white')
    draw = ImageDraw.Draw(img)
    
    # Draw a simple bar chart
    bars = [100, 150, 200, 250]  # heights
    colors = ['red', 'blue', 'green', 'orange']
    labels = ['Q1', 'Q2', 'Q3', 'Q4']
    
    for i, height in enumerate(bars):
        x = 50 + i * 100
        draw.rectangle([x, 350-height, x+60, 350], fill=colors[i])
        draw.text((x+20, 360), labels[i], fill='black')
    
    draw.text((200, 50), 'Sample Bar Chart', fill='black')
    draw.text((180, 80), 'Quarterly Sales Data', fill='gray')
    
    img.save(os.path.join(images_dir, 'chart.png'))
    print('✅ Created: chart.png')
    
    # Create a nature scene
    img = Image.new('RGB', (400, 300), color='lightblue')
    draw = ImageDraw.Draw(img)
    
    # Draw sun
    draw.ellipse([320, 30, 370, 80], fill='yellow')
    
    # Draw clouds
    draw.ellipse([50, 40, 150, 80], fill='white')
    draw.ellipse([200, 60, 280, 100], fill='white')
    
    # Draw ground
    draw.rectangle([0, 200, 400, 300], fill='lightgreen')
    
    # Draw tree
    draw.rectangle([180, 120, 200, 200], fill='brown')  # trunk
    draw.ellipse([150, 80, 230, 150], fill='darkgreen')  # leaves
    
    draw.text((150, 250), 'Beautiful Day', fill='darkgreen')
    
    img.save(os.path.join(images_dir, 'nature.png'))
    print('✅ Created: nature.png')
    
    # Create a technical diagram
    img = Image.new('RGB', (450, 350), color='white')
    draw = ImageDraw.Draw(img)
    
    # Draw boxes for a simple flowchart
    boxes = [
        (50, 50, 150, 100, 'Input'),
        (200, 50, 300, 100, 'Process'), 
        (350, 50, 450, 100, 'Output'),
        (125, 150, 225, 200, 'Decision'),
        (125, 250, 225, 300, 'End')
    ]
    
    for x1, y1, x2, y2, text in boxes:
        if text == 'Decision':
            # Draw diamond
            center_x, center_y = (x1+x2)//2, (y1+y2)//2
            points = [(center_x, y1), (x2, center_y), (center_x, y2), (x1, center_y)]
            draw.polygon(points, outline='blue', width=2)
        else:
            draw.rectangle([x1, y1, x2, y2], outline='blue', width=2)
        
        # Add text
        text_x = (x1 + x2) // 2 - len(text) * 3
        text_y = (y1 + y2) // 2 - 5
        draw.text((text_x, text_y), text, fill='blue')
    
    draw.text((170, 20), 'Process Flow', fill='black')
    
    img.save(os.path.join(images_dir, 'diagram.png'))
    print('✅ Created: diagram.png')
    
    print(f'\n🎉 All sample images created in {images_dir}/')

if __name__ == "__main__":
    create_sample_images()
