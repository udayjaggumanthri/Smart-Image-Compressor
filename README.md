# Image Compressor

A powerful Django web application for compressing images while preserving quality. Upload single or multiple images and compress them to under 90KB with optimal quality retention.

## 🚀 Features

- **Multiple Image Upload**: Upload up to 10 images simultaneously
- **Smart Compression**: Automatically compresses images to under 90KB while preserving quality
- **Format Support**: Supports JPG, JPEG, PNG, and WebP formats
- **Batch Processing**: Process multiple images in one go with progress indication
- **Quality Preservation**: Uses advanced algorithms to maintain image quality during compression
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Download Options**: Download individual images or all compressed images at once
- **Batch Statistics**: View comprehensive compression statistics and savings
- **Drag & Drop**: Intuitive drag-and-drop interface for easy file uploads

## 🛠️ Technology Stack

- **Backend**: Django 5.2.5
- **Image Processing**: Pillow (PIL) 11.3.0
- **Frontend**: Bootstrap 5.1.3, HTML5, CSS3, JavaScript
- **Database**: SQLite (default, easily configurable for PostgreSQL/MySQL)
- **Icons**: Font Awesome 6.0.0

## 📋 Requirements

- Python 3.8+
- Django 5.2.5
- Pillow 11.3.0
- See `requirements.txt` for complete dependencies

## 🔧 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/udayjaggumanthri/imagecompressor.git
cd imagecompressor
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Media Directories
```bash
# On Windows
mkdir media\uploads media\compressed

# On macOS/Linux
mkdir -p media/uploads media/compressed
```

### 6. Run Development Server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` in your browser.

## 📖 Usage

### Single Image Compression
1. Navigate to the home page
2. Click "Browse" or drag & drop an image
3. Preview your selected image
4. Click "Compress Images"
5. View results and download compressed image

### Multiple Image Compression
1. Select multiple images using Ctrl+click or Shift+click
2. Or drag & drop multiple images onto the upload area
3. Preview all selected images as thumbnails
4. Click "Compress Images" to start batch processing
5. View batch statistics and individual results
6. Download individual images or all at once

### Supported Formats
- **JPEG/JPG**: Optimized with progressive encoding
- **PNG**: Color reduction and optimization for smaller files
- **WebP**: Advanced compression with quality preservation

## 🎯 Compression Algorithm

The application uses a sophisticated multi-step compression process:

1. **Format Optimization**: Converts RGBA to RGB for JPEG compatibility
2. **Quality Adjustment**: Starts with high quality and reduces incrementally
3. **Progressive Encoding**: Uses progressive JPEG for better compression
4. **Intelligent Resizing**: Reduces dimensions if size target isn't met
5. **Format-Specific Optimization**: 
   - PNG: Color quantization and optimization
   - JPEG: Progressive encoding with quality adjustment
   - WebP: Advanced compression algorithms

## 📁 Project Structure

```
imagecompressor/
├── compressor/                 # Main Django app
│   ├── migrations/            # Database migrations
│   ├── templates/             # HTML templates
│   │   └── compressor/
│   │       ├── base.html      # Base template
│   │       ├── upload.html    # Upload page
│   │       ├── detail.html    # Single image details
│   │       ├── list.html      # Image gallery
│   │       └── batch_results.html # Batch results
│   ├── models.py              # Database models
│   ├── views.py               # View logic
│   ├── forms.py               # Form definitions
│   ├── utils.py               # Compression utilities
│   └── urls.py                # URL patterns
├── imagecompressor/           # Django project settings
├── media/                     # Media files
│   ├── uploads/               # Original uploaded images
│   └── compressed/            # Compressed images
├── static/                    # Static files (CSS, JS, images)
├── requirements.txt           # Python dependencies
├── manage.py                  # Django management script
└── README.md                  # This file
```

## 🔧 Configuration

### Settings
Key settings in `imagecompressor/settings.py`:

```python
# Media files configuration
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Maximum file upload size (adjust as needed)
FILE_UPLOAD_MAX_MEMORY_SIZE = 50 * 1024 * 1024  # 50MB
```

### Customization
- **Compression Target**: Modify `target_size_kb` in `utils.py`
- **Maximum Files**: Change limit in `forms.py`
- **File Size Limit**: Adjust in `forms.py` validation

## 🚀 Deployment

### Production Considerations
1. **Static Files**: Configure static file serving
2. **Media Files**: Set up proper media file handling
3. **Database**: Use PostgreSQL or MySQL for production
4. **Security**: Update `SECRET_KEY` and security settings
5. **HTTPS**: Enable SSL/TLS for secure file uploads

### Environment Variables
Create a `.env` file for production:
```
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com
DATABASE_URL=your-database-url
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Uday Jaggumanthri**
- GitHub: [@udayjaggumanthri](https://github.com/udayjaggumanthri)
- Email: uday.jaggumanthri@example.com

## 🙏 Acknowledgments

- Django framework for the robust web foundation
- Pillow library for powerful image processing capabilities
- Bootstrap for responsive UI components
- Font Awesome for beautiful icons

## 📊 Performance

- **Compression Ratio**: Typically achieves 60-90% size reduction
- **Quality Retention**: Maintains visual quality while meeting size targets
- **Processing Speed**: Optimized for fast batch processing
- **Memory Efficiency**: Handles large images with minimal memory usage

## 🐛 Known Issues

- Large batch uploads (>10 images) may take longer to process
- Very small images (<10KB) may not compress significantly
- WebP format support depends on Pillow compilation

## 🔮 Future Enhancements

- [ ] User authentication and image history
- [ ] Custom compression settings per user
- [ ] API endpoints for programmatic access
- [ ] Advanced image editing features
- [ ] Cloud storage integration
- [ ] Real-time compression progress tracking
