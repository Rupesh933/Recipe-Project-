<<<<<<< HEAD
# Recipe Project

A Django-based web application for managing and searching recipes. Users can add, view, update, and delete recipes with images and descriptions.

## Table of Contents
- [Project Overview](#project-overview)
- [Setup Instructions](#setup-instructions)
- [Project Structure](#project-structure)
- [Step-by-Step Implementation](#step-by-step-implementation)
- [Features](#features)
- [How to Use](#how-to-use)
- [Database Models](#database-models)
- [URL Routing](#url-routing)
- [Troubleshooting](#troubleshooting)

---

## Project Overview

**Recipe Project** is a Django web application that allows users to:
- Create new recipes with name, description, and images
- View all recipes in a table format
- Search recipes by name
- Update existing recipes
- Delete recipes

**Technology Stack:**
- Backend: Django 6.0.1
- Database: SQLite3
- Frontend: HTML5, Bootstrap 5 CSS
- Image Handling: Django ImageField

---

## Setup Instructions

### Step 1: Create Virtual Environment
```bash
# Create a virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# OR on Mac/Linux
source venv/bin/activate
```

### Step 2: Install Dependencies
```bash
# Install Django
pip install django

# Install Pillow for image handling
pip install Pillow
```

### Step 3: Create Django Project
```bash
# Create project folder
django-admin startproject RecipeProject

# Navigate to project folder
cd RecipeProject
```

### Step 4: Create Django App
```bash
# Create the 'vege' app
python manage.py startapp vege
```

### Step 5: Configure Settings
Add `'vege'` to `INSTALLED_APPS` in `RecipeProject/settings.py`

### Step 6: Create Database Models
Define the Receipe model in `vege/models.py`

### Step 7: Create Database Migrations
```bash
# Create migration files
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate
```

### Step 8: Create Views
Implement view functions in `vege/views.py`

### Step 9: Configure URLs
Set up URL routing in `vege/urls.py` and `RecipeProject/urls.py`

### Step 10: Create Templates
Build HTML templates in `vege/templates/vege/`

### Step 11: Configure Media Files
Set media URL and root in settings for image uploads

### Step 12: Run Development Server
```bash
python manage.py runserver
```

Access the application at `http://127.0.0.1:8000/recipes/`

---

## Project Structure

```
RecipeProject/
├── RecipeProject/              # Main project settings
│   ├── __init__.py
│   ├── settings.py             # Project configuration
│   ├── urls.py                 # Main URL routing
│   ├── asgi.py
│   └── wsgi.py
├── vege/                        # Django app
│   ├── migrations/              # Database migrations
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   ├── templates/
│   │   └── vege/                # HTML templates
│   │       ├── base.html        # Base template
│   │       ├── recipe.html      # Main recipe page
│   │       └── update_recipe.html  # Update recipe page
│   ├── static/
│   │   └── vege/
│   │       └── style.css        # Custom CSS
│   ├── __init__.py
│   ├── admin.py                 # Admin configuration
│   ├── apps.py
│   ├── models.py                # Data models
│   ├── views.py                 # View functions
│   ├── urls.py                  # App URL routing
│   └── tests.py
├── media/                       # User uploads (images)
│   └── receipe_img/             # Recipe images folder
├── db.sqlite3                   # SQLite database
├── manage.py                    # Django management script
└── README.md                    # This file
```

---

## Step-by-Step Implementation

### STEP 1: Create Project & App Structure
Created Django project `RecipeProject` with app `vege`

### STEP 2: Define the Receipe Model
**File:** `vege/models.py`

```python
class Receipe(models.Model):
    receipe_name = models.CharField(max_length=100)
    receipe_description = models.TextField()
    receipe_image = models.ImageField(upload_to='receipe_img')
```

**Fields:**
- `receipe_name`: Text field for recipe name (max 100 chars)
- `receipe_description`: Large text field for recipe details
- `receipe_image`: Image field that uploads to `media/receipe_img/` folder

### STEP 3: Create Database & Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```
This creates the SQLite database with the Receipe table.

### STEP 4: Register Model in Admin Panel
**File:** `vege/admin.py`
- Registered `Receipe` model in Django admin for easy management

### STEP 5: Create View Functions
**File:** `vege/views.py`

#### a) `recipes()` View
- **Purpose:** Display all recipes and handle sorting and searching
- **Features:**
  - GET request: Display recipes with optional search filter
  - POST request: Add new recipe to database
  - Search: Filter recipes by name using `.filter(receipe_name__icontains=search)`

#### b) `delete_recipe()` View
- **Purpose:** Delete a recipe by ID
- **Process:** Get recipe → Delete → Redirect to recipes page

#### c) `update_recipe()` View
- **Purpose:** Update existing recipe details
- **Features:**
  - Display current recipe data in form
  - Update name, description, and/or image
  - Save changes to database

### STEP 6: Configure URL Routing
**File:** `vege/urls.py`
```python
urlpatterns = [
    path('recipes/', views.recipes, name='recipes'),           # Main recipe page
    path('delete/<int:id>/', views.delete_recipe),             # Delete recipe
    path('update_recipe/<int:id>/', views.update_recipe),      # Update recipe
]
```

**File:** `RecipeProject/urls.py`
```python
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('vege.urls'))                 # Include vege app URLs
]
```

### STEP 7: Configure Media Settings
**File:** `RecipeProject/settings.py`
```python
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

This allows users to upload and serve images.

### STEP 8: Create Base Template
**File:** `vege/templates/vege/base.html`
- Common HTML structure for all pages
- Bootstrap 5 CDN for styling
- Static CSS file inclusion

### STEP 9: Create Recipe Page Template
**File:** `vege/templates/vege/recipe.html`

**Sections:**
1. **Add Recipe Form**
   - Input: Recipe name, description
   - File upload for image
   - POST method to create new recipe

2. **Search Form**
   - GET method to search recipes
   - Filter by recipe name with `icontains` (case-insensitive)

3. **Display Recipes Table**
   - Loop through all recipes
   - Show: ID, Name, Description, Image
   - Delete and Update buttons for each recipe
   - Lazy loading for images (performance optimization)

### STEP 10: Create Update Recipe Template
**File:** `vege/templates/vege/update_recipe.html`
- Form to edit existing recipe
- Pre-populate current values
- Update or cancel options

### STEP 11: Add Custom CSS
**File:** `vege/static/vege/style.css`
- Custom styling for the application

### STEP 12: Configuration & Optimization
**Settings in** `RecipeProject/settings.py`:
- `DEBUG = True` (for development)
- Installed apps: Added `'vege'`
- Database: SQLite3
- Media and static files configuration

---

## Features

### ✅ Add Recipe
1. Go to `/recipes/`
2. Fill in recipe name, description, and upload image
3. Click "Add Recipe" button
4. Recipe is saved to database and displayed in table

### ✅ View Recipes
- All recipes display in a table format
- Shows recipe image (with lazy loading)
- Displays name and description

### ✅ Search Recipe
1. Enter recipe name in search box
2. Click "Search" button
3. Results filter to matching recipes (case-insensitive)

### ✅ Update Recipe
1. Click "Update" button on any recipe row
2. Edit name, description, and/or image
3. Click submit to save changes
4. Redirect to recipes list

### ✅ Delete Recipe
1. Click "Delete" button on any recipe row
2. Recipe is removed from database
3. Page refreshes to show updated list

---

## Database Models

### Receipe Model
```python
class Receipe(models.Model):
    receipe_name = CharField(max_length=100)        # Recipe title
    receipe_description = TextField()                # Detailed description
    receipe_image = ImageField(upload_to='receipe_img')  # Image file
    
    # Auto-generated fields:
    id                                               # Primary key
    created_at (optional)                            # Can add timestamp
```

---

## URL Routing

| URL | View Function | Method | Purpose |
|-----|---------------|--------|---------|
| `/recipes/` | `recipes()` | GET/POST | Display & create recipes |
| `/recipes/?search=<query>` | `recipes()` | GET | Search recipes by name |
| `/delete/<id>/` | `delete_recipe()` | GET | Delete recipe by ID |
| `/update_recipe/<id>/` | `update_recipe()` | GET/POST | Update recipe by ID |

---

## How to Use

### Running the Application

1. **Activate Virtual Environment**
   ```bash
   venv\Scripts\activate
   ```

2. **Run Django Development Server**
   ```bash
   python manage.py runserver
   ```

3. **Access Application**
   - Open browser: `http://127.0.0.1:8000/recipes/`

### Creating a Recipe

1. Go to `/recipes/` page
2. Fill the "Add Recipe" form:
   - Recipe Name: e.g., "Pasta Carbonara"
   - Recipe Description: e.g., "A classic Italian pasta..."
   - File input: Select an image
3. Click "Add Recipe"
4. You'll be redirected and should see your recipe in the table

### Searching Recipes

1. Go to search box on `/recipes/` page
2. Type recipe name (e.g., "Pasta")
3. Click "Search"
4. Table updates to show only matching recipes
5. Leave empty and search to see all recipes

### Updating a Recipe

1. Find recipe in table
2. Click "Update" button
3. Modify any field:
   - Name
   - Description
   - Image (optional)
4. Click submit
5. Changes are saved and you return to recipe list

### Deleting a Recipe

1. Find recipe in table
2. Click "Delete" button
3. Recipe is immediately removed from database and list

---

## Troubleshooting

### Issue: "No module named 'vege'"
**Solution:** Add `'vege'` to `INSTALLED_APPS` in `settings.py`

### Issue: Images not displaying
**Solution:** Ensure `MEDIA_URL` and `MEDIA_ROOT` are configured in settings, and `Pillow` package is installed

### Issue: Database errors
**Solution:** Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Issue: Search/Form freezes UI
**Solution:** 
- Ensure form has `action="/recipes/"` and `method="get"` attributes
- Images have `loading="lazy"` for performance
- Already applied in this project

### Issue: Static files not found
**Solution:** Collect static files:
```bash
python manage.py collectstatic
```

---

## Future Enhancements

✨ **Possible Features:**
- Add ratings/reviews for recipes
- Filter by cuisine type or ingredients
- User authentication (create-only for logged-in users)
- Recipe categories/tags
- Difficulty level indicator
- Cooking time and servings
- Ingredient list management
- Print recipe functionality
- Share on social media

---

## Author
Created as a Django learning project demonstrating CRUD (Create, Read, Update, Delete) operations.

## License
Open source - Feel free to modify and use as needed.

---

**Last Updated:** March 15, 2026#   R e c i p e - P r o j e c t -  
 