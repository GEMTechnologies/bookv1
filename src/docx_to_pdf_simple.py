"""
Simple DOCX to PDF Converter
============================
Uses LibreOffice for perfect DOCX to PDF conversion.
Preserves all formatting, images, tables exactly as they are.
"""

import os
import subprocess
import shutil
from pathlib import Path
from flask import Flask, render_template_string, request, send_file, jsonify
from werkzeug.utils import secure_filename
import tempfile

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500 MB
app.config['UPLOAD_FOLDER'] = tempfile.mkdtemp()

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DOCX to PDF Converter</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        
        body {
            font-family: 'Segoe UI', system-ui, sans-serif;
            background: linear-gradient(135deg, #1a365d 0%, #2c5282 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 2rem;
        }
        
        .container {
            background: white;
            border-radius: 16px;
            padding: 3rem;
            max-width: 600px;
            width: 100%;
            box-shadow: 0 20px 40px rgba(0,0,0,0.3);
        }
        
        h1 {
            font-size: 1.75rem;
            color: #1a365d;
            margin-bottom: 0.5rem;
            text-align: center;
        }
        
        .subtitle {
            color: #64748b;
            text-align: center;
            margin-bottom: 2rem;
            font-size: 0.95rem;
        }
        
        .features {
            background: #f0f9ff;
            border-radius: 8px;
            padding: 1rem;
            margin-bottom: 2rem;
        }
        
        .features ul {
            list-style: none;
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 0.5rem;
        }
        
        .features li {
            font-size: 0.875rem;
            color: #334155;
        }
        
        .features li::before {
            content: "✓ ";
            color: #059669;
            font-weight: bold;
        }
        
        .upload-zone {
            border: 3px dashed #cbd5e1;
            border-radius: 12px;
            padding: 3rem 2rem;
            text-align: center;
            cursor: pointer;
            transition: all 0.3s;
            margin-bottom: 1.5rem;
        }
        
        .upload-zone:hover {
            border-color: #2563eb;
            background: #f8fafc;
        }
        
        .upload-zone.dragover {
            border-color: #2563eb;
            background: #eff6ff;
        }
        
        .upload-icon { font-size: 3rem; margin-bottom: 1rem; }
        .upload-text { color: #475569; margin-bottom: 0.5rem; }
        .upload-hint { color: #94a3b8; font-size: 0.875rem; }
        
        input[type="file"] { display: none; }
        
        .file-info {
            display: none;
            background: #f8fafc;
            border-radius: 8px;
            padding: 1rem;
            margin-bottom: 1.5rem;
            align-items: center;
            gap: 1rem;
        }
        
        .file-info.active { display: flex; }
        
        .file-icon { font-size: 2rem; }
        .file-name { font-weight: 600; color: #1e293b; }
        .file-size { font-size: 0.875rem; color: #64748b; }
        
        .remove-btn {
            margin-left: auto;
            background: #fef2f2;
            color: #dc2626;
            border: none;
            padding: 0.5rem 1rem;
            border-radius: 6px;
            cursor: pointer;
        }
        
        .btn {
            width: 100%;
            padding: 1rem;
            background: linear-gradient(135deg, #2563eb, #1d4ed8);
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.2s;
        }
        
        .btn:hover { transform: translateY(-2px); }
        .btn:disabled { opacity: 0.6; cursor: not-allowed; transform: none; }
        
        .progress {
            display: none;
            margin-top: 1.5rem;
        }
        
        .progress.active { display: block; }
        
        .progress-bar {
            height: 8px;
            background: #e2e8f0;
            border-radius: 4px;
            overflow: hidden;
        }
        
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #2563eb, #7c3aed);
            width: 0%;
            transition: width 0.3s;
        }
        
        .progress-text {
            text-align: center;
            color: #64748b;
            font-size: 0.875rem;
            margin-top: 0.5rem;
        }
        
        .message {
            padding: 1rem;
            border-radius: 8px;
            margin-bottom: 1rem;
            display: none;
        }
        
        .message.success {
            display: block;
            background: #dcfce7;
            color: #166534;
        }
        
        .message.error {
            display: block;
            background: #fef2f2;
            color: #dc2626;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>📄 DOCX → PDF</h1>
        <p class="subtitle">Convert your Word document to PDF with perfect formatting</p>
        
        <div class="features">
            <ul>
                <li>Preserves all images</li>
                <li>Keeps table formatting</li>
                <li>Maintains fonts & styles</li>
                <li>Supports 1000+ pages</li>
            </ul>
        </div>
        
        <div id="message" class="message"></div>
        
        <form id="uploadForm" enctype="multipart/form-data">
            <div class="upload-zone" id="uploadZone" onclick="document.getElementById('fileInput').click()">
                <div class="upload-icon">📁</div>
                <div class="upload-text">Drop your DOCX file here</div>
                <div class="upload-hint">or click to browse (max 500 MB)</div>
            </div>
            
            <input type="file" id="fileInput" name="file" accept=".docx,.doc" onchange="handleFile(this)">
            
            <div class="file-info" id="fileInfo">
                <span class="file-icon">📝</span>
                <div>
                    <div class="file-name" id="fileName">document.docx</div>
                    <div class="file-size" id="fileSize">0 KB</div>
                </div>
                <button type="button" class="remove-btn" onclick="removeFile()">Remove</button>
            </div>
            
            <button type="submit" class="btn" id="convertBtn" disabled>
                🚀 Convert to PDF
            </button>
        </form>
        
        <div class="progress" id="progress">
            <div class="progress-bar">
                <div class="progress-fill" id="progressFill"></div>
            </div>
            <div class="progress-text" id="progressText">Converting...</div>
        </div>
    </div>
    
    <script>
        const uploadZone = document.getElementById('uploadZone');
        const fileInput = document.getElementById('fileInput');
        const fileInfo = document.getElementById('fileInfo');
        const convertBtn = document.getElementById('convertBtn');
        const form = document.getElementById('uploadForm');
        const progress = document.getElementById('progress');
        const progressFill = document.getElementById('progressFill');
        const progressText = document.getElementById('progressText');
        const message = document.getElementById('message');
        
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
            if (e.dataTransfer.files.length) {
                fileInput.files = e.dataTransfer.files;
                handleFile(fileInput);
            }
        });
        
        function handleFile(input) {
            const file = input.files[0];
            if (!file) return;
            
            document.getElementById('fileName').textContent = file.name;
            document.getElementById('fileSize').textContent = formatSize(file.size);
            
            uploadZone.style.display = 'none';
            fileInfo.classList.add('active');
            convertBtn.disabled = false;
            message.className = 'message';
        }
        
        function removeFile() {
            fileInput.value = '';
            uploadZone.style.display = 'block';
            fileInfo.classList.remove('active');
            convertBtn.disabled = true;
        }
        
        function formatSize(bytes) {
            if (bytes < 1024) return bytes + ' B';
            if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
            return (bytes / (1024 * 1024)).toFixed(1) + ' MB';
        }
        
        form.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const formData = new FormData();
            formData.append('file', fileInput.files[0]);
            
            convertBtn.disabled = true;
            progress.classList.add('active');
            progressFill.style.width = '20%';
            progressText.textContent = 'Uploading...';
            
            try {
                progressFill.style.width = '50%';
                progressText.textContent = 'Converting with LibreOffice...';
                
                const response = await fetch('/convert', {
                    method: 'POST',
                    body: formData
                });
                
                progressFill.style.width = '80%';
                
                if (response.ok) {
                    progressFill.style.width = '100%';
                    progressText.textContent = 'Download starting...';
                    
                    const blob = await response.blob();
                    const url = window.URL.createObjectURL(blob);
                    const a = document.createElement('a');
                    a.href = url;
                    a.download = fileInput.files[0].name.replace(/\.docx?$/i, '.pdf');
                    a.click();
                    window.URL.revokeObjectURL(url);
                    
                    message.className = 'message success';
                    message.textContent = '✅ PDF created successfully!';
                    
                    setTimeout(() => {
                        progress.classList.remove('active');
                        progressFill.style.width = '0%';
                        convertBtn.disabled = false;
                    }, 1000);
                } else {
                    const error = await response.json();
                    throw new Error(error.error || 'Conversion failed');
                }
            } catch (error) {
                message.className = 'message error';
                message.textContent = '❌ ' + error.message;
                progress.classList.remove('active');
                convertBtn.disabled = false;
            }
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
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
    
    if not file.filename.lower().endswith(('.docx', '.doc')):
        return jsonify({"error": "Please upload a .docx or .doc file"}), 400
    
    try:
        # Save uploaded file
        filename = secure_filename(file.filename)
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(input_path)
        
        # Convert using LibreOffice
        output_dir = app.config['UPLOAD_FOLDER']
        
        result = subprocess.run([
            'libreoffice',
            '--headless',
            '--convert-to', 'pdf',
            '--outdir', output_dir,
            input_path
        ], capture_output=True, text=True, timeout=600)  # 10 minute timeout for large files
        
        if result.returncode != 0:
            return jsonify({"error": f"Conversion failed: {result.stderr}"}), 500
        
        # Find the output PDF
        pdf_filename = Path(filename).stem + '.pdf'
        pdf_path = os.path.join(output_dir, pdf_filename)
        
        if not os.path.exists(pdf_path):
            return jsonify({"error": "PDF was not created"}), 500
        
        # Send the PDF
        response = send_file(
            pdf_path,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=pdf_filename
        )
        
        # Cleanup (after response)
        @response.call_on_close
        def cleanup():
            try:
                os.remove(input_path)
                os.remove(pdf_path)
            except:
                pass
        
        return response
        
    except subprocess.TimeoutExpired:
        return jsonify({"error": "Conversion timed out (file too large?)"}), 500
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    print("""
╔══════════════════════════════════════════════════════════════════════╗
║              DOCX TO PDF CONVERTER                                   ║
╠══════════════════════════════════════════════════════════════════════╣
║  Open your browser to: http://localhost:5000                        ║
║                                                                      ║
║  ✓ Uses LibreOffice for perfect conversion                          ║
║  ✓ Preserves all images, tables, formatting                         ║
║  ✓ Supports large files (1000+ pages)                               ║
╚══════════════════════════════════════════════════════════════════════╝
""")
    app.run(host='0.0.0.0', port=5000, debug=True)
