from celery import shared_task
from PIL import Image
import os


@shared_task
def compress_recipe_image(recipe_id):
    """
    Compress recipe image asynchronously
    """
    from .models import Recipe
    
    try:
        recipe = Recipe.objects.get(id=recipe_id)
        if recipe.image:
            img_path = recipe.image.path
            img = Image.open(img_path)
            
            # Convert to RGB if necessary
            if img.mode in ('RGBA', 'LA', 'P'):
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = background
            
            # Resize if too large (max 1200px width)
            if img.width > 1200:
                ratio = 1200 / img.width
                new_size = (1200, int(img.height * ratio))
                img = img.resize(new_size, Image.Resampling.LANCZOS)
            
            # Save with optimization
            img.save(img_path, 'JPEG', quality=85, optimize=True)
            return f"Image compressed for recipe {recipe_id}"
    except Recipe.DoesNotExist:
        return f"Recipe {recipe_id} not found"
    except Exception as e:
        return f"Error compressing image: {str(e)}"

