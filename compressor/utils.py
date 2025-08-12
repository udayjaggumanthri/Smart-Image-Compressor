import os
import io
from PIL import Image
from django.core.files.base import ContentFile
from django.conf import settings


def compress_image(image_file, target_size_kb=90, min_quality=20):
    """
    Compress an image to be under the target size while preserving quality.
    
    Args:
        image_file: Django UploadedFile object
        target_size_kb: Target file size in KB (default: 90)
        min_quality: Minimum quality to maintain (default: 20)
    
    Returns:
        tuple: (compressed_file, original_size, compressed_size)
    """
    target_size_bytes = target_size_kb * 1024
    
    # Open the image
    img = Image.open(image_file)
    
    # Convert RGBA to RGB if necessary (for JPEG compatibility)
    if img.mode in ('RGBA', 'LA', 'P'):
        # Create a white background
        background = Image.new('RGB', img.size, (255, 255, 255))
        if img.mode == 'P':
            img = img.convert('RGBA')
        background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
        img = background
    
    # Get original file size
    original_size = image_file.size
    
    # Get file extension and format
    file_extension = os.path.splitext(image_file.name)[1].lower()
    if file_extension in ['.jpg', '.jpeg']:
        format_type = 'JPEG'
        file_extension = '.jpg'
    elif file_extension == '.png':
        format_type = 'PNG'
    elif file_extension == '.webp':
        format_type = 'WebP'
    else:
        format_type = 'JPEG'
        file_extension = '.jpg'
    
    # Start with high quality and reduce if needed
    quality = 95
    compressed_file = None
    
    while quality >= min_quality:
        # Create a BytesIO object to hold the compressed image
        output = io.BytesIO()
        
        # Save with current quality
        if format_type == 'PNG':
            # For PNG, we use optimize and reduce colors if needed
            img_copy = img.copy()
            if quality < 80:
                # Reduce colors for smaller file size
                img_copy = img_copy.quantize(colors=256)
            img_copy.save(output, format=format_type, optimize=True)
        else:
            # For JPEG and WebP
            save_kwargs = {
                'format': format_type,
                'quality': quality,
                'optimize': True
            }
            if format_type == 'JPEG':
                save_kwargs['progressive'] = True
            
            img.save(output, **save_kwargs)
        
        # Check file size
        compressed_size = output.tell()
        
        if compressed_size <= target_size_bytes or quality <= min_quality:
            # Create Django file object
            output.seek(0)
            compressed_file = ContentFile(
                output.getvalue(),
                name=f"compressed_{os.path.splitext(os.path.basename(image_file.name))[0]}{file_extension}"
            )
            break
        
        # Reduce quality for next iteration
        quality -= 5
    
    # If still too large, try resizing the image
    if compressed_file is None or compressed_size > target_size_bytes:
        # Calculate new dimensions (reduce by 10% each iteration)
        scale_factor = 0.9
        max_iterations = 10
        iteration = 0
        
        while iteration < max_iterations:
            new_width = int(img.width * (scale_factor ** (iteration + 1)))
            new_height = int(img.height * (scale_factor ** (iteration + 1)))
            
            if new_width < 100 or new_height < 100:
                break
            
            # Resize image
            resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
            
            # Try compression again with resized image
            output = io.BytesIO()
            
            if format_type == 'PNG':
                resized_img.save(output, format=format_type, optimize=True)
            else:
                save_kwargs = {
                    'format': format_type,
                    'quality': max(quality, min_quality),
                    'optimize': True
                }
                if format_type == 'JPEG':
                    save_kwargs['progressive'] = True
                
                resized_img.save(output, **save_kwargs)
            
            compressed_size = output.tell()
            
            if compressed_size <= target_size_bytes:
                output.seek(0)
                compressed_file = ContentFile(
                    output.getvalue(),
                    name=f"compressed_{os.path.splitext(os.path.basename(image_file.name))[0]}{file_extension}"
                )
                break
            
            iteration += 1
    
    return compressed_file, original_size, compressed_size


def get_file_size_display(size_bytes):
    """Convert bytes to human readable format."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    else:
        return f"{size_bytes / (1024 * 1024):.1f} MB"
