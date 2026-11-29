# SmartHire – AI-Based Resume Analyzer

SmartHire is a beginner-friendly resume analysis prototype. It compares text from a resume with a job description and reports:
- A rough keyword-overlap percentage
- Keywords found in both texts
- Keywords present in the job description but absent from the resume

## Features
- Simple Streamlit interface
- Resume and job-description text input
- Keyword overlap analysis
- Suggestions for relevant keywords to review

## Tech stack
- Python
- Streamlit

## Run locally
1. Install Python 3.10 or newer.
2. Clone or download this repository.
3. Open a terminal in the project directory.
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the app:

   ```bash
   streamlit run app.py
   ```

## Limitations
This prototype uses basic keyword matching, not a trained AI model, and it does not determine a person's suitability for a job. It does not upload or save text by design. Use suggestions only if they accurately reflect your skills.

## Future improvements
- PDF resume text extraction
- Better keyword normalization and skill taxonomy
- Categorized feedback for technical and soft skills
- NLP-based semantic similarity
