# Task Manager – Flask & MySQL

A web-based Task Manager application built using **Python Flask, MySQL, HTML, CSS, and JavaScript**. Users can register, log in, and manage their personal tasks through a simple dashboard.

## 🚀 Features

### User Authentication
- User registration with username, email, and password.
- Secure password hashing using Werkzeug.
- User login and logout.
- Session-based authentication.
- Protected routes using a custom `login_required` decorator.
- User profile endpoint.

### Task Management
- Create new tasks.
- View all personal tasks.
- Retrieve individual tasks.
- Update task titles and completion status.
- Delete tasks.
- Validate incoming JSON data.
- Restrict task access to their respective owners.

### Database
- MySQL database integration.
- Separate `users` and `tasks` tables.
- Primary key and foreign key relationships.
- User-specific task records.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| MySQL | Database |
| mysql-connector-python | MySQL connectivity |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality |
| Werkzeug | Password hashing |
| python-dotenv | Environment configuration |

## 📁 Project Structure

```text
Task-App-Project/
│
├── app.py
├── auth.py
├── database.py
├── routes.py
├── .env
├── .env.example
├── .gitignore
├── README.md
│
└── templates/
    ├── index.html
    ├── login.html
    └── register.html
```

## 🔐 Authentication API

| Method | Endpoint | Description |
|---|---|---|
| POST | `/register` | Register a new user |
| POST | `/login` | Authenticate user |
| GET | `/profile` | Get logged-in user details |
| POST | `/logout` | Log out user |

## 📝 Task Management API

All task endpoints require authentication.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tasks` | Create a task |
| GET | `/tasks` | Retrieve all personal tasks |
| GET | `/tasks/<task_id>` | Retrieve a single task |
| PUT | `/tasks/<task_id>` | Update a task |
| DELETE | `/tasks/<task_id>` | Delete a task |

### Example API Requests

**1. Create a task**

`POST /tasks`

```json
{
  "title": "Learn Flask"
}
```

**2. Update a task**

`PUT /tasks/1`

```json
{
  "title": "Learn Flask Authentication",
  "completed": true
}
```

**3. Delete a task**

`DELETE /tasks/1`

## 🗄️ Database Design

The application uses two MySQL tables.

### Users Table

| Column | Description |
|---|---|
| id | Primary key |
| username | User's name |
| email | User's email |
| password | Hashed password |
| created_at | Account creation timestamp |

### Tasks Table

| Column | Description |
|---|---|
| id | Primary key |
| title | Task title |
| completed | Task completion status |
| user_id | Foreign key referencing `users.id` |

**Relationship:** One user can have multiple tasks. Each task belongs to one user.

The `user_id` foreign key enforces referential integrity at the database level, while application queries restrict users to their own tasks.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/niteshsharma4801/Task-App-Project.git
```

### 2. Navigate into the project

```bash
cd Task-App-Project
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install Flask mysql-connector-python python-dotenv
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=task_manager
SECRET_KEY=your_secret_key
```

Never upload your actual `.env` file to GitHub.

### 6. Configure MySQL

Create the database:

```sql
CREATE DATABASE task_manager;
USE task_manager;
```

Create the users table:

```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

Create the tasks table:

```sql
CREATE TABLE tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    completed BOOLEAN DEFAULT FALSE,
    user_id INT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

If your tables already exist, ensure their structure and foreign key match the definitions above rather than creating them again.

### 7. Run the application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

## 🔒 Security Practices

- Passwords are stored as hashes rather than plain text.
- Environment variables are used for database credentials and Flask's secret key.
- Protected endpoints require authentication.
- SQL queries use parameterized statements.
- Task queries are filtered by the logged-in user's ID.

## 👨‍💻 Author

**Nitesh Sharma**

GitHub: [@niteshsharma4801](https://github.com/niteshsharma4801)

---

⭐ If you find this project useful, feel free to explore the repository and provide feedback.

**Built with Python, Flask, and MySQL.**