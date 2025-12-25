"""
Web Interface for Professional Book Designer
==============================================
Upload DOCX files and download professionally designed PDF books.
Handles 1000+ page documents efficiently with true book design.
"""

import os
import tempfile
import shutil
from pathlib import Path
from datetime import datetime

from flask import Flask, render_template_string, request, send_file, jsonify, redirect, url_for
from werkzeug.utils import secure_filename

# Import our professional designer
from professional_book_designer import ProfessionalBookDesigner, BOOK_THEMES, BookDesignTheme

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500 MB max file size
app.config['UPLOAD_FOLDER'] = tempfile.mkdtemp()

ALLOWED_EXTENSIONS = {'docx'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Professional Book Designer</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }
        
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: linear-gradient(135deg, #1a365d 0%, #2c5282 50%, #3182ce 100%);
            min-height: 100vh;
            padding: 2rem;
        }
        
        .container {
            max-width: 900px;
            margin: 0 auto;
        }
        
        .card {
            background: white;
            border-radius: 16px;
            padding: 2.5rem;
            box-shadow: 0 20px 40px rgba(0,0,0,0.3);
        }
        
        h1 {
            font-size: 2rem;
            font-weight: 700;
            color: #1a202c;
            margin-bottom: 0.5rem;
            text-align: center;
        }
        
        .subtitle {
            color: #718096;
            text-align: center;
            margin-bottom: 1rem;
        }
        
        .features-banner {
            background: linear-gradient(90deg, #ebf4ff, #e9d8fd);
            border-radius: 8px;
            padding: 1rem;
            margin-bottom: 2rem;
            text-align: center;
            font-size: 0.9rem;
            color: #4a5568;
        }
        
        .features-banner strong {
            color: #1a365d;
        }
        
        .highlight {
            color: #667eea;
            font-weight: 600;
        }
        
        .upload-zone {
            border: 3px dashed #e2e8f0;
            border-radius: 12px;
            padding: 3rem 2rem;
            text-align: center;
            transition: all 0.3s;
            cursor: pointer;
            margin-bottom: 1.5rem;
        }
        
        .upload-zone:hover {
            border-color: #667eea;
            background: #f7fafc;
        }
        
        .upload-zone.dragover {
            border-color: #667eea;
            background: #ebf4ff;
        }
        
        .upload-icon {
            font-size: 3rem;
            margin-bottom: 1rem;
        }
        
        .upload-text {
            color: #4a5568;
            margin-bottom: 0.5rem;
        }
        
        .upload-hint {
            color: #a0aec0;
            font-size: 0.875rem;
        }
        
        input[type="file"] {
            display: none;
        }
        
        .form-group {
            margin-bottom: 1.5rem;
        }
        
        label {
            display: block;
            font-weight: 500;
            color: #4a5568;
            margin-bottom: 0.5rem;
        }
        
        input[type="text"], select {
            width: 100%;
            padding: 0.75rem 1rem;
            border: 2px solid #e2e8f0;
            border-radius: 8px;
            font-size: 1rem;
            transition: border-color 0.2s;
        }
        
        input[type="text"]:focus, select:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .theme-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
            gap: 1rem;
            margin-top: 0.5rem;
        }
        
        .theme-option {
            position: relative;
        }
        
        .theme-option input {
            position: absolute;
            opacity: 0;
        }
        
        .theme-option label {
            display: flex;
            flex-direction: column;
            align-items: center;
            padding: 1rem;
            border: 2px solid #e2e8f0;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.2s;
        }
        
        .theme-option input:checked + label {
            border-color: #667eea;
            background: #ebf4ff;
        }
        
        .theme-preview {
            width: 40px;
            height: 40px;
            border-radius: 8px;
            margin-bottom: 0.5rem;
        }
        
        .theme-name {
            font-size: 0.875rem;
            color: #4a5568;
        }
        
        .btn {
            display: inline-block;
            padding: 1rem 2rem;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
            width: 100%;
        }
        
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(102, 126, 234, 0.3);
        }
        
        .btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            transform: none;
        }
        
        .file-info {
            display: flex;
            align-items: center;
            padding: 1rem;
            background: #f7fafc;
            border-radius: 8px;
            margin-bottom: 1.5rem;
        }
        
        .file-icon {
            font-size: 2rem;
            margin-right: 1rem;
        }
        
        .file-details h3 {
            font-size: 1rem;
            color: #2d3748;
            margin-bottom: 0.25rem;
        }
        
        .file-details p {
            font-size: 0.875rem;
            color: #718096;
        }
        
        .remove-file {
            margin-left: auto;
            background: #fed7d7;
            color: #c53030;
            border: none;
            padding: 0.5rem 1rem;
            border-radius: 6px;
            cursor: pointer;
            font-weight: 500;
        }
        
        .progress-container {
            display: none;
            margin-bottom: 1.5rem;
        }
        
        .progress-bar {
            height: 8px;
            background: #e2e8f0;
            border-radius: 4px;
            overflow: hidden;
        }
        
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #667eea, #764ba2);
            width: 0%;
            transition: width 0.3s;
        }
        
        .progress-text {
            text-align: center;
            color: #718096;
            margin-top: 0.5rem;
            font-size: 0.875rem;
        }
        
        .message {
            padding: 1rem;
            border-radius: 8px;
            margin-bottom: 1.5rem;
        }
        
        .message.success {
            background: #c6f6d5;
            color: #22543d;
        }
        
        .message.error {
            background: #fed7d7;
            color: #c53030;
        }
        
        .features {
            display: grid;
            grid-template-columns: repeat(6, 1fr);
            gap: 0.8rem;
            margin-top: 2rem;
            padding-top: 2rem;
            border-top: 1px solid #e2e8f0;
        }
        
        .feature {
            text-align: center;
        }
        
        .feature-icon {
            font-size: 1.5rem;
            margin-bottom: 0.5rem;
        }
        
        .feature-text {
            font-size: 0.75rem;
            color: #718096;
        }
        
        @media (max-width: 600px) {
            .features {
                grid-template-columns: repeat(3, 1fr);
            }
            
            .theme-grid {
                grid-template-columns: repeat(2, 1fr);
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="card">
            <h1>📚 Professional Book Designer</h1>
            <p class="subtitle">Transform your DOCX into a <span class="highlight">professionally designed</span> book</p>
            
            <div class="features-banner">
                <strong>✨ True Book Design:</strong> Chapter openers • Drop caps • Pull quotes • Sidebars • Professional typography • 1000+ pages supported
            </div>
            
            {% if message %}
            <div class="message {{ message_type }}">{{ message }}</div>
            {% endif %}
            
            <form id="uploadForm" method="POST" enctype="multipart/form-data" action="/convert">
                <!-- File Upload Zone -->
                <div class="upload-zone" id="uploadZone" onclick="document.getElementById('fileInput').click()">
                    <div class="upload-icon">📖</div>
                    <p class="upload-text">Drag & drop your DOCX manuscript here</p>
                    <p class="upload-hint">Supports documents up to 500 MB (1000+ pages)</p>
                </div>
                <input type="file" id="fileInput" name="file" accept=".docx" onchange="handleFileSelect(this)">
                
                <!-- File Info (shown when file selected) -->
                <div class="file-info" id="fileInfo" style="display: none;">
                    <span class="file-icon">📝</span>
                    <div class="file-details">
                        <h3 id="fileName">document.docx</h3>
                        <p id="fileSize">0 KB</p>
                    </div>
                    <button type="button" class="remove-file" onclick="removeFile()">Remove</button>
                </div>
                
                <!-- Options -->
                <div class="form-group">
                    <label>Choose a Design Theme</label>
                    <div class="theme-grid">
                        <div class="theme-option">
                            <input type="radio" name="theme" id="theme-academic" value="academic" checked>
                            <label for="theme-academic">
                                <div class="theme-preview" style="background: linear-gradient(135deg, #1a365d, #c53030);"></div>
                                <span class="theme-name">Academic</span>
                            </label>
                        </div>
                        <div class="theme-option">
                            <input type="radio" name="theme" id="theme-modern" value="modern">
                            <label for="theme-modern">
                                <div class="theme-preview" style="background: linear-gradient(135deg, #1a202c, #3182ce);"></div>
                                <span class="theme-name">Modern</span>
                            </label>
                        </div>
                        <div class="theme-option">
                            <input type="radio" name="theme" id="theme-elegant" value="elegant">
                            <label for="theme-elegant">
                                <div class="theme-preview" style="background: linear-gradient(135deg, #44337a, #d69e2e);"></div>
                                <span class="theme-name">Elegant</span>
                            </label>
                        </div>
                        <div class="theme-option">
                            <input type="radio" name="theme" id="theme-business" value="business">
                            <label for="theme-business">
                                <div class="theme-preview" style="background: linear-gradient(135deg, #0d2137, #38a169);"></div>
                                <span class="theme-name">Business</span>
                            </label>
                        </div>
                        <div class="theme-option">
                            <input type="radio" name="theme" id="theme-textbook" value="textbook">
                            <label for="theme-textbook">
                                <div class="theme-preview" style="background: linear-gradient(135deg, #1a472a, #dd6b20);"></div>
                                <span class="theme-name">Textbook</span>
                            </label>
                        </div>
                        <div class="theme-option">
                            <input type="radio" name="theme" id="theme-novel" value="novel">
                            <label for="theme-novel">
                                <div class="theme-preview" style="background: linear-gradient(135deg, #2d3748, #718096);"></div>
                                <span class="theme-name">Novel</span>
                            </label>
                        </div>
                    </div>
                </div>
                
                <div class="form-group">
                    <label for="title">Book Title (optional)</label>
                    <input type="text" id="title" name="title" placeholder="Auto-detected from document">
                </div>
                
                <div class="form-group">
                    <label for="author">Author (optional)</label>
                    <input type="text" id="author" name="author" placeholder="Your name">
                </div>
                
                <!-- Progress -->
                <div class="progress-container" id="progressContainer">
                    <div class="progress-bar">
                        <div class="progress-fill" id="progressFill"></div>
                    </div>
                    <p class="progress-text" id="progressText">Designing your book... This may take several minutes for large manuscripts.</p>
                </div>
                
                <button type="submit" class="btn" id="convertBtn">
                    📚 Design My Book
                </button>
            </form>
            
            <div class="features">
                <div class="feature">
                    <div class="feature-icon">📖</div>
                    <div class="feature-text">Chapter Openers</div>
                </div>
                <div class="feature">
                    <div class="feature-icon">🔤</div>
                    <div class="feature-text">Drop Caps</div>
                </div>
                <div class="feature">
                    <div class="feature-icon">💬</div>
                    <div class="feature-text">Pull Quotes</div>
                </div>
                <div class="feature">
                    <div class="feature-icon">📊</div>
                    <div class="feature-text">Tables & Images</div>
                </div>
                <div class="feature">
                    <div class="feature-icon">📑</div>
                    <div class="feature-text">Auto TOC</div>
                </div>
                <div class="feature">
                    <div class="feature-icon">✨</div>
                    <div class="feature-text">Pro Typography</div>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        const uploadZone = document.getElementById('uploadZone');
        const fileInput = document.getElementById('fileInput');
        const fileInfo = document.getElementById('fileInfo');
        const form = document.getElementById('uploadForm');
        
        // Drag and drop
        uploadZone.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadZone.classList.add('dragover');
        });
        
        uploadZone.addEventListener('dragleave', () => {
            uploadZone.classList.remove('dragover');
        });
        
        uploadZone.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadZone.classList.remove('dragover');
            const files = e.dataTransfer.files;
            if (files.length > 0) {
                fileInput.files = files;
                handleFileSelect(fileInput);
            }
        });
        
        function handleFileSelect(input) {
            const file = input.files[0];
            if (file) {
                document.getElementById('fileName').textContent = file.name;
                document.getElementById('fileSize').textContent = formatFileSize(file.size);
                uploadZone.style.display = 'none';
                fileInfo.style.display = 'flex';
            }
        }
        
        function removeFile() {
            fileInput.value = '';
            uploadZone.style.display = 'block';
            fileInfo.style.display = 'none';
        }
        
        function formatFileSize(bytes) {
            if (bytes === 0) return '0 Bytes';
            const k = 1024;
            const sizes = ['Bytes', 'KB', 'MB', 'GB'];
            const i = Math.floor(Math.log(bytes) / Math.log(k));
            return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
        }
        
        form.addEventListener('submit', function() {
            document.getElementById('convertBtn').disabled = true;
            document.getElementById('convertBtn').textContent = '⏳ Converting...';
            document.getElementById('progressContainer').style.display = 'block';
            
            // Simulate progress
            let progress = 0;
            const interval = setInterval(() => {
                progress += Math.random() * 15;
                if (progress > 90) progress = 90;
                document.getElementById('progressFill').style.width = progress + '%';
            }, 500);
        });
    </script>
</body>
</html>
'''


@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)


@app.route('/convert', methods=['POST'])
def convert():
    if 'file' not in request.files:
        return render_template_string(HTML_TEMPLATE, message="No file uploaded", message_type="error")
    
    file = request.files['file']
    
    if file.filename == '':
        return render_template_string(HTML_TEMPLATE, message="No file selected", message_type="error")
    
    if not allowed_file(file.filename):
        return render_template_string(HTML_TEMPLATE, message="Please upload a .docx file", message_type="error")
    
    try:
        # Save uploaded file
        filename = secure_filename(file.filename)
        upload_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(upload_path)
        
        # Get options
        theme = request.form.get('theme', 'academic')
        title = request.form.get('title') or None
        author = request.form.get('author') or None
        
        # Design the book professionally
        output_filename = f"{Path(filename).stem}_designed.pdf"
        output_path = os.path.join(app.config['UPLOAD_FOLDER'], output_filename)
        
        designer = ProfessionalBookDesigner(
            docx_path=upload_path,
            theme=theme,
            title=title,
            author=author,
        )
        designer.design(output_path)
        
        # Clean up input file
        os.remove(upload_path)
        
        # Send the PDF
        return send_file(
            output_path,
            as_attachment=True,
            download_name=output_filename,
            mimetype='application/pdf'
        )
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        return render_template_string(
            HTML_TEMPLATE, 
            message=f"Conversion error: {str(e)}", 
            message_type="error"
        )


if __name__ == '__main__':
    print("""
╔══════════════════════════════════════════════════════════════════════╗
║              PROFESSIONAL BOOK DESIGNER - Web Interface             ║
╠══════════════════════════════════════════════════════════════════════╣
║  Open your browser to: http://localhost:5000                        ║
║                                                                      ║
║  Upload your DOCX manuscript and get a professionally designed PDF  ║
║  with chapter openers, drop caps, pull quotes, and more!            ║
║                                                                      ║
║  Supports documents up to 1000+ pages                               ║
╚══════════════════════════════════════════════════════════════════════╝
""")
    app.run(host='0.0.0.0', port=5000, debug=True)
