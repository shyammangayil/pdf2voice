# PDF-to-Audiobook-MP4 System

A modular, extensible Python system that converts PDF documents into synchronized MP4 audiobooks.

The system automatically detects scanned documents, falls back to OCR when necessary, cleans text artifacts, and uses Text-to-Speech (TTS) engines to generate narrated videos with static page visuals.

> **Note:** Layout intelligence has not been implemented yet.

## 🌟 Features

- **Smart Detection:** Automatically distinguishes between digital and scanned PDFs.
- **OCR Fallback:** Pluggable OCR support (PaddleOCR, Tesseract, Surya) for scanned documents.
- **Text Cleaning:** Removes page numbers and repeated headers/footers, and fixes hyphenation artifacts.
- **Canonical AST:** A strict, decoupled intermediate representation (`Book`, `Chapter`, `Page`, `Chunk`) ensuring downstream tools never couple directly to PDF extraction.
- **Modular TTS:** Interchangeable TTS providers (Kokoro, Piper, OpenAI, gTTS).
- **Timeline Synchronization:** Proportionally maps audio duration to page visuals based on word count.
- **FFmpeg Rendering:** Compiles images and audio segments into a single, high-quality MP4.

## 🛠️ Prerequisites

1. **Python 3.12+**
   - Ensure Python 3.12 or later is installed.

2. **FFmpeg**
   - Install FFmpeg and add it to your system `PATH`.
   - **Windows:** Download from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/), extract the archive, and add the `bin` folder to your Environment Variables.
   - **Verify installation:**

     ```powershell
     ffmpeg -version
     ```

3. **OCR Engine (Optional)**
   - Tesseract OCR or PaddleOCR, if you plan to process scanned PDFs.

## 🚀 Quick Start

### 1. Automated Setup

Run the provided PowerShell setup script to create the virtual environment and install dependencies:

```powershell
.\setup.ps1
```

### 2. Run the Application

Run the application using the following command pattern:

```powershell
python app.py <input-pdf> --mode <video|audio> --output <output-file>
```

## 🌟 Sample Commands

The following examples use *Jane Eyre* by Charlotte Brontë.

**Generate an MP4 audiobook (video mode):**

```powershell
python app.py samples/samples3/Jane_eyre_-_Charllote_Bronte.pdf --mode video --output output/output3.1/Jane_eyre_-_Charllote_Bronte.mp4
```

**Generate an audio audiobook (audio mode):**

```powershell
python app.py samples/samples3/Jane_eyre_-_Charllote_Bronte.pdf --mode audio --output output/output3.1/Jane_eyre_-_Charllote.mp4
```
