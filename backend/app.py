from flask import Flask, request, jsonify
from flask_cors import CORS
import PyPDF2
import os
import json
from werkzeug.utils import secure_filename

app = Flask(__name__)
CORS(app)  # Allow frontend to communicate with backend

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max file size

# Create uploads folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    """Check if uploaded file is a PDF"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(pdf_path):
    """
    Extract text from all pages of a PDF
    Returns: List of dictionaries with page number and text content
    """
    extracted_data = []
    
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            total_pages = len(pdf_reader.pages)
            
            # Check if PDF is empty
            if total_pages == 0:
                return {'error': 'PDF file is empty', 'data': []}
            
            # Extract text from each page
            for page_num in range(total_pages):
                page = pdf_reader.pages[page_num]
                text = page.extract_text()
                
                # Split text into lines for better table formatting
                if text.strip():
                    lines = text.split('\n')
                    for line_num, line in enumerate(lines):
                        if line.strip():  # Only add non-empty lines
                            extracted_data.append({
                                'page': page_num + 1,
                                'line': line_num + 1,
                                'content': line.strip()
                            })
            
            # Check if any text was extracted
            if not extracted_data:
                return {'error': 'No text found in PDF. It may be scanned or image-based.', 'data': []}
            
            return {'success': True, 'data': extracted_data, 'total_pages': total_pages}
    
    except PyPDF2.errors.PdfReadError:
        return {'error': 'Invalid or corrupted PDF file', 'data': []}
    except Exception as e:
        return {'error': f'Error reading PDF: {str(e)}', 'data': []}

@app.route('/')
def home():
    """Health check endpoint"""
    return jsonify({'status': 'Backend is running', 'message': 'Upload a PDF to /upload'})

@app.route('/upload', methods=['POST'])
def upload_file():
    """
    Handle PDF upload and text extraction
    """
    # Check if file is in request
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    
    # Check if filename is empty
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # Check if file is PDF
    if not allowed_file(file.filename):
        return jsonify({'error': 'Only PDF files are allowed'}), 400
    
    try:
        # Save uploaded file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Extract text from PDF
        result = extract_text_from_pdf(filepath)
        
        # Delete uploaded file after processing (save space)
        os.remove(filepath)
        
        # Check for errors
        if 'error' in result:
            return jsonify(result), 400
        
        return jsonify({
            'success': True,
            'filename': filename,
            'total_pages': result['total_pages'],
            'total_rows': len(result['data']),
            'data': result['data']
        }), 200
    
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

if __name__ == '__main__':
    print("=" * 50)
    print("Invoice Search Tool Backend Started")
    print("=" * 50)
    print("Backend running at: http://localhost:5000")
    print("Upload endpoint: http://localhost:5000/upload")
    print("=" * 50)
    app.run(debug=True, port=5000)