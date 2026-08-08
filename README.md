# Vehicle Tracking System

A web-based **Vehicle Tracking System** built with **Python, Flask, SQLite, and EasyOCR**.  
The system allows users to search vehicle details using a vehicle registration number or by uploading a vehicle number plate image.

## Features

- 🔎 Search vehicle details using registration number
- 📷 Detect vehicle registration numbers from images using EasyOCR
- 🚗 View registered vehicles
- ➕ Add new vehicles
- ✏️ Edit vehicle information
- 🗑️ Delete vehicle records
- 🔍 Search vehicles from the admin section
- 🔐 Admin login
- 💾 SQLite database for storing vehicle information
- 🌐 Flask-based web interface
- 📱 Can be accessed through a local network or ngrok tunnel

## Technologies Used

- **Python**
- **Flask**
- **SQLite**
- **EasyOCR**
- **PyTorch**
- **HTML5**
- **CSS3**
- **Regular Expressions (Regex)**

## Project Structure

```text
Vehicle-Tracking-System/
│
├── app.py
├── database.py
├── create_database.py
├── detect_plate.py
├── requirements.txt
├── vehicles.db
├── .gitignore
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   ├── index.html
│   ├── result.html
│   ├── admin_login.html
│   ├── admin_dashboard.html
│   ├── add_vehicle.html
│   ├── edit_vehicle.html
│   └── view_vehicles.html
│
└── test_images/
    ├── car1.jpg
    └── car2.jpg
```

## How It Works

### 1. Vehicle Number Search

The user enters a vehicle registration number on the home page.

The Flask application searches the SQLite database and displays the corresponding vehicle information.

### 2. Number Plate Detection

The user can upload an image containing a vehicle number plate.

EasyOCR extracts the text from the image. The application then processes the detected text and searches for an Indian vehicle registration number using a regular expression pattern.

Example:

```text
HP01H5011
```

### 3. Admin Section

The administrator can log in and manage registered vehicles.

Admin functions include:

- View vehicles
- Search vehicles
- Add vehicles
- Edit vehicles
- Delete vehicles

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/AshrafJameel/Vehicle-Tracking-System.git
cd Vehicle-Tracking-System
```

### 2. Create a virtual environment (recommended)

Windows:

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the database

If a database needs to be created from scratch:

```bash
python create_database.py
```

## Running the Application

Start the Flask application:

```bash
python app.py
```

The application will normally be available at:

```text
http://127.0.0.1:5000
```

You can also access it from another device on the same network using the local IP address shown by Flask.

## Admin Login

The current application uses the following demo administrator credentials:

```text
Username: admin
Password: admin123
```

> For a production application, authentication should use securely stored password hashes instead of hard-coded credentials.

## OCR Notes

EasyOCR may display messages such as:

```text
Neither CUDA nor MPS are available - defaulting to CPU.
```

This means OCR is running using the CPU instead of a supported GPU. It is a performance message, not an application error.

## Future Improvements

- User authentication with hashed passwords
- Role-based access control
- Improved number plate detection accuracy
- Automatic plate image cropping
- Vehicle entry and exit tracking
- Date and time based tracking
- Search and filtering improvements
- Deployment to a cloud platform
- Responsive UI improvements
- Better OCR preprocessing

## Author

**Ashraf Jameel**

GitHub: https://github.com/AshrafJameel

## License

This project is intended for educational and demonstration purposes.
