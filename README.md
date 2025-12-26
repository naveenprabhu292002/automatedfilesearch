
# Invoice Search Tool

This is a simple **browser-based web app** that helps extract text from PDF files and lets you **search and filter the data easily**.
It is mainly useful for working with **PDF invoices**, but it can also be used for **any text-based PDF**.

The main idea is to avoid opening PDFs and using Ctrl + F again and again. Instead, everything is shown in a searchable table.

---

## Quick Start

### Prerequisites

* Python 3.7 or above
* VS Code
* Basic idea of running commands in terminal

---

## Installation & Setup

### 1. Install Python dependencies

Open terminal inside the **backend** folder and run:

```bash
pip install -r requirements.txt
```

---

### 2. Start the backend server

```bash
python app.py
```

If everything is working fine, you will see something like:

```
 Invoice Search Tool Backend Started
 Backend running at: http://localhost:5000
```

---

### 3. Open the frontend

Go to the **frontend** folder.

You can open `index.html` in either of these ways:

* Right-click → **Open with Live Server** (recommended)
* OR just double-click `index.html`

If you use Live Server, the page will open at:

```
http://127.0.0.1:5500
```

---

##  How to Use the App

### Step 1: Upload PDF

* Open `index.html` in the browser
* Click on the upload area or drag & drop a PDF file
* Click **Upload & Process**

---

### Step 2: Search & Filter

* After processing, the results page will open automatically
* Use the search box at the top
* You can search using:

  * Invoice number
  * Product name
  * Any keyword
* The table updates instantly while typing
* Manually copy whatever data you need

---

## 🛠 Troubleshooting

### Backend not starting

* Make sure you are inside the **backend folder**
* Check if port `5000` is already used
* If needed, change the port in `app.py`

---

### CORS or connection errors

* Make sure the backend is running first
* Check that frontend is calling `http://localhost:5000`
* Try refreshing the browser

---

### PDF issues

**“No text found in PDF”**

* The PDF may be scanned or image-based
* OCR is not enabled yet

**“Invalid or corrupted PDF”**

* Try opening the PDF normally
* Re-export or download it again

---

## Project Structure

```
invoice-search-tool/
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── uploads/
└── frontend/
    ├── index.html
    ├── results.html
    ├── style.css
```

---

##  Technical Overview

### Backend

* Flask is used to handle file upload and APIs
* PyPDF2 extracts text from multi-page PDFs
* Flask-CORS allows frontend and backend communication

### Frontend

* Pure HTML, CSS, and JavaScript
* sessionStorage is used to store extracted data temporarily
* Real-time search filters table rows instantly
* Drag & drop upload supported

---







