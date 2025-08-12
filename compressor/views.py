from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from django.http import JsonResponse
from .models import CompressedImage
from .forms import ImageUploadForm
from .utils import compress_image, get_file_size_display
import logging

logger = logging.getLogger(__name__)


def upload_image(request):
    """View to handle multiple image upload and compression."""
    print(f"Request method: {request.method}")
    print(f"Request FILES: {request.FILES}")
    print(f"Request POST: {request.POST}")

    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        print(f"Form is valid: {form.is_valid()}")
        if not form.is_valid():
            print(f"Form errors: {form.errors}")

        if form.is_valid():
            try:
                images = form.cleaned_data['images']
                # Ensure images is always a list
                if not isinstance(images, list):
                    images = [images] if images else []
                compressed_images = []
                total_original_size = 0
                total_compressed_size = 0
                successful_compressions = 0
                failed_compressions = []

                for image_file in images:
                    try:
                        # Create a new CompressedImage object for each image
                        compressed_image_obj = CompressedImage()
                        compressed_image_obj.original_image = image_file
                        compressed_image_obj.original_size = image_file.size
                        compressed_image_obj.save()

                        # Compress the image
                        compressed_file, original_size, compressed_size = compress_image(image_file)

                        # Save compressed image
                        compressed_image_obj.compressed_image.save(
                            compressed_file.name,
                            compressed_file,
                            save=False
                        )
                        compressed_image_obj.compressed_size = compressed_size
                        compressed_image_obj.compressed_at = timezone.now()
                        compressed_image_obj.compression_ratio = compressed_image_obj.get_compression_percentage()
                        compressed_image_obj.save()

                        compressed_images.append(compressed_image_obj)
                        total_original_size += original_size
                        total_compressed_size += compressed_size
                        successful_compressions += 1

                    except Exception as e:
                        logger.error(f"Error compressing image {image_file.name}: {str(e)}")
                        failed_compressions.append(f"{image_file.name}: {str(e)}")
                        # Clean up if the object was created
                        if 'compressed_image_obj' in locals() and compressed_image_obj.pk:
                            compressed_image_obj.delete()

                # Show results
                if successful_compressions > 0:
                    total_savings = ((total_original_size - total_compressed_size) / total_original_size) * 100 if total_original_size > 0 else 0

                    success_message = (
                        f'Successfully compressed {successful_compressions} image{"s" if successful_compressions != 1 else ""}! '
                        f'Total savings: {get_file_size_display(total_original_size - total_compressed_size)} '
                        f'({total_savings:.1f}% reduction)'
                    )
                    messages.success(request, success_message)

                if failed_compressions:
                    error_message = f'Failed to compress {len(failed_compressions)} image{"s" if len(failed_compressions) != 1 else ""}: ' + '; '.join(failed_compressions[:3])
                    if len(failed_compressions) > 3:
                        error_message += f' and {len(failed_compressions) - 3} more...'
                    messages.error(request, error_message)

                # Redirect to batch results or single image detail
                if len(compressed_images) == 1:
                    return redirect('image_detail', pk=compressed_images[0].pk)
                elif len(compressed_images) > 1:
                    return redirect('batch_results', ids=','.join(str(img.pk) for img in compressed_images))
                else:
                    return redirect('upload_image')

            except Exception as e:
                logger.error(f"Error processing images: {str(e)}")
                messages.error(request, f'Error processing images: {str(e)}')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ImageUploadForm()

    # Get recent uploads for display
    recent_images = CompressedImage.objects.all()[:5]

    return render(request, 'compressor/upload.html', {
        'form': form,
        'recent_images': recent_images
    })


def image_detail(request, pk):
    """View to display details of a compressed image."""
    image = get_object_or_404(CompressedImage, pk=pk)

    context = {
        'image': image,
        'original_size_display': get_file_size_display(image.original_size),
        'compressed_size_display': get_file_size_display(image.compressed_size),
    }

    return render(request, 'compressor/detail.html', context)


def image_list(request):
    """View to display list of all compressed images."""
    images = CompressedImage.objects.all()

    return render(request, 'compressor/list.html', {
        'images': images
    })


def batch_results(request, ids):
    """View to display results of batch compression."""
    try:
        image_ids = [int(id.strip()) for id in ids.split(',') if id.strip()]
        images = CompressedImage.objects.filter(pk__in=image_ids).order_by('-compressed_at')

        if not images:
            messages.error(request, 'No images found.')
            return redirect('upload_image')

        # Calculate batch statistics
        total_original_size = sum(img.original_size for img in images)
        total_compressed_size = sum(img.compressed_size for img in images)
        total_savings = ((total_original_size - total_compressed_size) / total_original_size) * 100 if total_original_size > 0 else 0

        context = {
            'images': images,
            'batch_stats': {
                'total_images': len(images),
                'total_original_size': total_original_size,
                'total_compressed_size': total_compressed_size,
                'total_savings_bytes': total_original_size - total_compressed_size,
                'total_savings_percent': total_savings,
                'original_size_display': get_file_size_display(total_original_size),
                'compressed_size_display': get_file_size_display(total_compressed_size),
                'savings_display': get_file_size_display(total_original_size - total_compressed_size),
            }
        }

        return render(request, 'compressor/batch_results.html', context)

    except (ValueError, TypeError) as e:
        logger.error(f"Error parsing batch IDs: {str(e)}")
        messages.error(request, 'Invalid batch results request.')
        return redirect('upload_image')
