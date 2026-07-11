# My FastAPI Application

A modern, fast (high-performance), web framework for building APIs with Python 3.8+ based on standard Python type hints.

## 🚀 Features

*   **Fast**: Very high performance, on par with **NodeJS** and **Go** (thanks to Starlette and Pydantic).
*   **Fast to code**: Increase the speed to develop features by about 200% to 300%.
*   **Fewer bugs**: Reduce about 40% of human (developer) induced errors.
*   **Intuitive**: Great editor support. Completion everywhere. Less time debugging.
*   **Easy**: Designed to be easy to use and learn. Less time reading docs.
*   **Short**: Minimize code duplication. Multiple features from each parameter declaration.
*   **Robust**: Get production-ready code. With automatic interactive documentation.

## 🛠️ Prerequisites

Before running this project, ensure you have Python 3.8+ installed.

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/ram-ginnare/fastapi-tutorials.git](https://github.com/ram-ginnare/fastapi-tutorials.git)
   cd fastapi-tutorials

2. Create a virtual environment:
    python -m venv venv
    source venv/bin/activate  # On Windows use: venv\Scripts\activate

3. Install the dependencies:
    pip install fastapi uvicorn pyd
     
    or pip install -r requirements.txt

4.  Running the Application
    uvicorn main:app --reload

    main: The file main.py (the Python "module").

    app: The object created inside main.py with the line app = FastAPI().

    --reload: Makes the server restart after code changes. Only use this for development!

API Documentation
    Once the server is running, FastAPI automatically generates beautiful, interactive API documentation for you:

    Interactive Docs (Swagger UI): Go to http://127.0.0.1:8000/docs

    Alternative Docs (ReDoc): Go to http://127.0.0.1:8000/redoc