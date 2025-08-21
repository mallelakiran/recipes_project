# recipes_project
🍲 Recipe Explorer – A FastAPI + MySQL backend with a simple frontend to search, filter, and explore recipes.



🍲 Recipes Project
A full-stack recipe application that parses recipe data from JSON, stores it in MySQL, and exposes a REST API with pagination, sorting, and search functionality.
A minimal frontend displays recipes in a table with filters and details.
________________________________________
📂 Project Structure
recipes_project/
│── backend/
│   ├── main.py            # FastAPI backend (APIs)
│   ├── models.py          # SQLAlchemy ORM models
│   ├── database.py        # Database connection
│   ├── load_data.py       # Script to load JSON data into DB
│   ├── requirements.txt   # Backend dependencies
│   └── US_recipes.json    # Recipe dataset
│
│── frontend/
│   └── index.html         # Simple UI consuming the API
________________________________________
⚙️ Setup Instructions
1. Clone the Project
git clone <your-repo-url>
cd recipes_project
2. Create Virtual Environment
cd backend
python -m venv .venv
Activate: - Windows (PowerShell): powershell   .venv\Scripts\Activate.ps1 - Linux/macOS: bash   source .venv/bin/activate
3. Install Dependencies
pip install -r requirements.txt
________________________________________
🗄️ Database Setup
1.	Create database manually in MySQL Workbench (already done by you):
 	CREATE DATABASE recipesdb CHARACTER SET utf8mb4;
2.	Create user (if not already done):
 	CREATE USER 'recipe_user'@'localhost' IDENTIFIED BY 'set password';
GRANT ALL PRIVILEGES ON recipesdb.* TO 'recipe_user'@'localhost';
FLUSH PRIVILEGES;
3.	Ensure table exists (if manual):
 	CREATE TABLE recipes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cuisine VARCHAR(255),
    title VARCHAR(255),
    rating FLOAT,
    prep_time INT,
    cook_time INT,
    total_time INT,
    description TEXT,
    nutrients JSON,
    serves VARCHAR(50),
    calories INT
);
________________________________________
📥 Load Data
Run the script to load recipes from JSON into MySQL:
cd backend
python load_data.py
________________________________________
🚀 Run Backend (FastAPI)
uvicorn main:app --reload
API runs at:
👉 http://127.0.0.1:8000
Interactive Swagger Docs:
👉 http://127.0.0.1:8000/docs
________________________________________
🌐 Run Frontend
In a separate terminal:
cd frontend
python -m http.server 5173
Open browser:
👉 http://127.0.0.1:5173
________________________________________
📡 API Endpoints
1. Get All Recipes (Paginated & Sorted)
GET /api/recipes?page=1&limit=10
Response:
{
  "page": 1,
  "limit": 10,
  "total": 25353,
  "data": [...]
}
2. Search Recipes
GET /api/recipes/search?title=chicken&cuisine=Indian&rating=>=4&total_time=<=60
Available Filters: - title → partial match
- cuisine → exact match
- rating → supports =, >=, <=
- total_time → supports =, >=, <=
- calories → supports =, >=, <=
________________________________________
🎨 Frontend Features
•	Recipe list with:
–	Title
–	Cuisine
–	Rating (stars)
–	Total Time
–	Serves
•	Row click → shows details:
–	Description
–	Time breakdown (prep/cook/total)
–	Nutrients (calories, protein, fat, etc.)
•	Filters connect directly to /api/recipes/search
•	Pagination: user can select 15–50 per page
________________________________________
🧪 Testing
1.	Run backend (uvicorn main:app --reload)
2.	Run frontend (python -m http.server 5173)
3.	Try:
–	http://127.0.0.1:8000/api/recipes?page=1&limit=20
–	http://127.0.0.1:8000/api/recipes/search?title=pie&rating=>=4.5
________________________________________
✅ Submission
Include: - All code - SQL schema (above) - Sample API requests/responses - README.md (this file)
________________________________________
