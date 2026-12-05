# ✅ Metrica Todo List Application

> **A Professional, Full‑Stack Todo List Web Application**
> Built with **Django**, **HTML**, **CSS**, **JavaScript**, version‑controlled using **Git & GitHub**, and **deployed online via Render**

---

## 🚀 Project Overview

**Metrica** is a robust, full‑stack web application that helps users efficiently manage daily tasks. The application allows users to create, update, and delete tasks in real time through a clean and intuitive interface.

This project demonstrates practical backend development using **Django**, frontend integration with **HTML, CSS, and JavaScript**, and real‑world **cloud deployment on Render**, making it ideal for portfolio, internship, and production‑ready use cases.

---

## 🎯 Key Objectives

* 📝 Simplify task management with a clean UI
* ⚙️ Implement strong backend logic using Django
* 🗄️ Persist data securely using a database
* 🌐 Deploy a live, production‑ready application
* 🚀 Follow industry‑standard development & deployment practices

---

## ✨ Features

* ➕ Add new tasks
* ✏️ Update existing tasks
* ❌ Delete completed or unwanted tasks
* 📋 View all tasks in an organized list
* 📱 Fully responsive design
* 🔐 Account signup and login with private per-user tasks
* ✅ Task completion, category and priority filters, search, and sorting
* 🔐 Secure Django backend
* 🌍 Live deployment using Render

---

## 🛠️ Tech Stack

### 🔹 Frontend

* **HTML5** – Structured and semantic markup
* **CSS3** – Responsive and modern styling
* **JavaScript (ES6+)** – Dynamic UI interactions

### 🔹 Backend

* **Django** – Python-based web framework
* **Django Templates** – Server-side rendering

### 🔹 Database

* **SQLite3** – Lightweight local development database
* **PostgreSQL** – Persistent multi-user production database via `DATABASE_URL`

### 🔹 Version Control & Deployment

* **Git** – Source code management
* **GitHub** – Repository hosting
* **Render** – Cloud deployment platform

---

## 📂 Project Structure

```
Todo_List/
│
├── manage.py
├── requirements.txt
├── README.md
│
├── todo_project/          # Main Django project
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── todo_app/              # Todo application
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
│
├── static/                # Static files
│   ├── css/
│   └── js/
│
└── db.sqlite3             # Database
```

---

## ⚙️ Installation & Local Setup

### 🔹 Prerequisites

* Python 3.10+
* Git
* Virtual Environment (recommended)

### 🔹 Clone the Repository

```bash
git clone https://github.com/your-username/Todo_List.git
cd Todo_List
```

### 🔹 Create & Activate Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows
```

### 🔹 Install Dependencies

```bash
pip install -r requirements.txt
```

### 🔹 Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 🔹 Start Development Server

```bash
python manage.py runserver
```

Visit 👉 **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

## 🌐 Live Deployment (Render)

This project is **successfully deployed on Render**.

### Deployment Highlights:

* 🚀 Production‑ready Django setup
* 🔧 Gunicorn used as WSGI server
* 🌍 Environment‑based settings
* 🔐 Secure configuration for deployment

**Live URL:** *(Render deployment link here)*
🔗 https://todo-list-u4b0.onrender.com
---

## 🔐 Security & Best Practices

* Debug mode disabled in production
* Environment variables for sensitive data
* Clean and modular Django architecture
* Production‑ready settings for Render

---

## 🧪 Testing

* Manual UI testing
* Backend logic verification
* Django system checks

---

## 🤝 Contribution Guidelines

Contributions are welcome! 🎉

1. Fork the repository
2. Create a new branch (`feature/your-feature`)
3. Commit your changes
4. Push to your branch
5. Create a Pull Request

---

## 📜 License

This project is licensed under the **MIT License** – free to use, modify, and distribute.

---

## 👨‍💻 Author

**Srimanta Bag (Simu)**

* GitHub: [https://github.com/DeveloperSimu](https://github.com/DeveloperSimu)
* Skills: **Django, Backend Development, Cloud Deployment, Web Development**

---

## ⭐ Support

If you like this project:

⭐ Star the repository
🍴 Fork it
🚀 Share it

---

> 💡 *"A simple Todo app becomes powerful when built with clean architecture and deployed professionally."*

## Accounts and private tasks

Users can create an account at `/accounts/signup/` and sign in at
`/accounts/login/`. Every task is stored with its owner; users can only list,
edit, complete, or delete their own tasks. Django stores passwords as secure
password hashes.

### Local account setup

```powershell
python manage.py migrate
python manage.py runserver
```

Create an account at `/accounts/signup/`; sign in later at `/accounts/login/`.
Tasks belong to the signed-in user and cannot be viewed or edited by other
accounts. Django stores passwords as secure hashes.

The local database is `db.sqlite3`. To keep tasks created before account
ownership was added, sign in as the intended owner and run this once:

```powershell
python manage.py claim_legacy_todos YOUR_USERNAME
```

This only assigns tasks that do not yet have an owner. It does not move tasks
between existing accounts.

### Render deployment

For persistent multi-user data, configure a managed PostgreSQL database and
set its connection string as the web service's `DATABASE_URL`. Set the Render
build command to `pip install -r requirements.txt && python manage.py migrate`.
Also set:

- `SECRET_KEY` to a new, private Django secret key.
- `DEBUG` to `False`.

The application uses `DATABASE_URL` when present and SQLite only for local
development. Do not rely on a service's temporary filesystem for task data.
Create your own account and claim any legacy tasks with
`python manage.py claim_legacy_todos YOUR_USERNAME`; this command only assigns
ownerless tasks and never changes tasks already owned by another user.
