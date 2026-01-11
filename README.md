# Multi-Modal Prompt Refinement System

This project refines raw multi-modal inputs (text, images, documents) into a standardized structured prompt format.

## How to run

1. **Activate virtual environment**:

Windows:
venv\Scripts\activate

makefile
Copy code

Mac/Linux:
source venv/bin/activate

markdown
Copy code

2. **Install required Python libraries**:
pip install -r requirements.txt

markdown
Copy code

3. **Run the FastAPI server**:
uvicorn main:app --reload

markdown
Copy code

4. **Open Swagger UI to test the API**:

Open your browser and go to:
http://127.0.0.1:8000/docs

pgsql
Copy code

5. **Use the POST /refine endpoint**:

- Enter your text input or upload files  
- Click **Execute** to get the structured JSON output