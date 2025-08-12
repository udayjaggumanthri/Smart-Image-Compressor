from django import forms
from .models import CompressedImage


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInput())
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = single_file_clean(data, initial)
        return result


class ImageUploadForm(forms.Form):
    """Form for uploading multiple images with validation for supported formats."""

    images = MultipleFileField(
        widget=MultipleFileInput(attrs={
            'class': 'form-control',
            'accept': '.jpg,.jpeg,.png,.webp',
            'id': 'imageInput',
            'multiple': True
        }),
        label='Select Images to Compress',
        help_text='You can select multiple images at once'
    )
    
    def clean_images(self):
        """Validate uploaded images format and size."""
        images = self.cleaned_data.get('images')

        # Handle both single file and multiple files
        if not isinstance(images, list):
            images = [images] if images else []

        # Filter out None values
        images = [img for img in images if img is not None]

        if not images:
            raise forms.ValidationError('Please select at least one image.')

        if len(images) > 10:
            raise forms.ValidationError('You can upload maximum 10 images at once.')

        valid_extensions = ['.jpg', '.jpeg', '.png', '.webp']

        for image in images:
            # Check file extension
            file_extension = image.name.lower().split('.')[-1]
            if f'.{file_extension}' not in valid_extensions:
                raise forms.ValidationError(
                    f'Invalid file format for {image.name}. Supported formats: JPG, JPEG, PNG, WebP'
                )

            # Check file size (max 50MB per image)
            if image.size > 50 * 1024 * 1024:
                raise forms.ValidationError(
                    f'Image {image.name} is too large. Maximum size is 50MB per image.'
                )

            # Check if it's actually an image
            try:
                from PIL import Image
                img = Image.open(image)
                img.verify()
                # Reset file pointer after verify
                image.seek(0)
            except Exception:
                raise forms.ValidationError(
                    f'Invalid image file: {image.name}. Please upload a valid image.'
                )

        return images
