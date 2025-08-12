from django.db import models
import os


class CompressedImage(models.Model):
    """Model to store information about uploaded and compressed images."""

    # Original uploaded image
    original_image = models.ImageField(upload_to='uploads/')

    # Compressed image
    compressed_image = models.ImageField(upload_to='compressed/', blank=True, null=True)

    # File sizes in bytes
    original_size = models.PositiveIntegerField(default=0)
    compressed_size = models.PositiveIntegerField(default=0)

    # Timestamps
    uploaded_at = models.DateTimeField(auto_now_add=True)
    compressed_at = models.DateTimeField(blank=True, null=True)

    # Compression ratio (percentage)
    compression_ratio = models.FloatField(default=0.0)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"Image uploaded at {self.uploaded_at.strftime('%Y-%m-%d %H:%M')}"

    @property
    def original_filename(self):
        """Get the original filename without path."""
        if self.original_image:
            return os.path.basename(self.original_image.name)
        return ""

    @property
    def compressed_filename(self):
        """Get the compressed filename without path."""
        if self.compressed_image:
            return os.path.basename(self.compressed_image.name)
        return ""

    def get_compression_percentage(self):
        """Calculate compression percentage."""
        if self.original_size > 0 and self.compressed_size > 0:
            return round(((self.original_size - self.compressed_size) / self.original_size) * 100, 2)
        return 0.0
