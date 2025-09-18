# Django To-Do List Application

![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white)

## 🌟 Welcome to My Django Journey - Episode 2

This project represents my continued exploration into Django web development, where I've built a functional To-Do List application. This application demonstrates fundamental CRUD (Create, Read, Update, Delete) operations and serves as a practical introduction to Django's MVC (Model-View-Template) architecture.

## 🚀 Features

- **Task Management**: Create, view, and delete tasks with a simple interface
- **Task Completion**: Toggle tasks between completed and not completed states
- **Clean UI**: Simple and intuitive user interface
- **Responsive Design**: Works on both desktop and mobile devices
- **Database Backed**: All tasks are stored in a SQLite database

## 🛠 Technical Stack

- **Backend**: Django 4.2+
- **Frontend**: HTML5 with Django Template Language
- **Database**: SQLite (development)
- **Styling**: Native HTML (minimalist approach)

## 📦 Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/django-todo.git
   cd django-todo
   ```

2. **Set up a virtual environment** (recommended)

   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**

   ```bash
   python manage.py migrate
   ```

5. **Create a superuser** (optional, for admin access)

   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**

   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Homepage: http://127.0.0.1:8000/
   - Task List: http://127.0.0.1:8000/tasks/
   - Admin panel: http://127.0.0.1:8000/admin/

## 🎯 Key Learning Points

This project helped me understand:

- **Models**: Created a `Task` model to store to-do items with fields for title, completion status, and creation date
- **Views**: Implemented function-based views for listing, creating, toggling, and deleting tasks
- **Templates**: Used Django's template language to create dynamic HTML pages
- **URL Routing**: Set up URL patterns to map URLs to the appropriate views
- **Database Operations**: Performed CRUD operations using Django's ORM
- **Form Handling**: Processed form submissions to create new tasks

## 🏗 Project Structure

```
django-todo/
├── config/                 # Project configuration
│   ├── __init__.py
│   ├── settings.py        # Django settings
│   ├── urls.py           # Main URL configuration
│   └── wsgi.py
├── todoapp/              # Main app directory
│   ├── migrations/       # Database migrations
│   ├── templates/        # HTML templates
│   │   └── todoapp/
│   │       ├── task_list.html  # List all tasks
│   │       ├── task_form.html  # Form to create a new task
│   │       └── landing.html    # Homepage
│   ├── __init__.py
│   ├── admin.py        # Admin configuration
│   ├── apps.py         # App configuration
│   ├── models.py       # Database models
│   ├── urls.py         # App URL configuration
│   └── views.py        # View functions
├── manage.py           # Django management script
└── db.sqlite3          # SQLite database (development)
```

## 📝 Usage

1. **View Tasks**: Navigate to the task list page to see all your to-do items
2. **Add a Task**: Click "Create Task" and enter a title for your new task
3. **Toggle Completion**: Click "Toggle" to mark a task as complete or incomplete
4. **Delete a Task**: Click "Delete" to remove a task from your list

## 🌱 Future Improvements

- [ ] Add user authentication
- [ ] Add due dates to tasks
- [ ] Implement task categories or tags
- [ ] Add search functionality
- [ ] Improve the UI with CSS/JavaScript
- [ ] Add task prioritization
- [ ] Implement task sharing between users

## 🤝 Contributing

I'm always looking to improve and learn! If you find any issues or have suggestions, feel free to open an issue or submit a pull request.

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

---

Built with ❤️ and Django by [Shemaiah Yaba-Shiaka]  
Connect with me on [Meet Yaba-Shiaka](https://meet-yabashiaka.vercel.app)
