# Task Management Application

A full-featured task management web application built with **Django + Django REST Framework + HTML/CSS/JavaScript**.

## 🎯 Features

### 👤 User Authentication & Authorization
- ✅ User registration with validation
- ✅ Secure login/logout
- ✅ User-based access control (users only see their own tasks)
- ✅ Session management

### ➕ Task Management (CRUD)
- ✅ Create tasks with title, description, due date, and status
- ✅ View all tasks in a responsive dashboard
- ✅ View detailed task information
- ✅ Update task details and status
- ✅ Delete tasks with confirmation

### 📊 Task Organization
- ✅ Task status tracking (Pending, In Progress, Completed)
- ✅ Due date management
- ✅ Filter tasks by status
- ✅ Timestamps for creation and updates
- ✅ Task sorting

### 🎨 Responsive User Interface
- ✅ Modern, responsive design
- ✅ Mobile-friendly layout
- ✅ Intuitive navigation
- ✅ Visual status indicators
- ✅ Color-coded task cards

### 🔌 REST API
- ✅ Full REST API with CRUD endpoints
- ✅ Task filtering by status
- ✅ User information endpoints
- ✅ JWT-compatible authentication
- ✅ JSON responses

## 🛠️ Technology Stack

- **Backend**: Django 6.1
- **API**: Django REST Framework
- **Database**: SQLite
- **Frontend**: HTML5 + CSS3 + Vanilla JavaScript
- **Authentication**: Django built-in authentication

## 📁 Project Structure

```
taskmanager/
├── taskmanager/           # Project settings
│   ├── settings.py       # Django configuration
│   ├── urls.py           # URL routing
│   ├── asgi.py
│   └── wsgi.py
├── tasks/                # Main app
│   ├── models.py         # Task model
│   ├── views.py          # Views and API viewsets
│   ├── serializers.py    # REST serializers
│   ├── admin.py          # Admin configuration
│   └── migrations/
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   └── tasks/
│       ├── register.html
│       ├── login.html
│       ├── dashboard.html
│       ├── create_task.html
│       ├── update_task.html
│       ├── task_detail.html
│       └── confirm_delete.html
├── manage.py            # Django CLI
└── db.sqlite3          # Database
```

## 🚀 Getting Started

### Installation

1. **Clone/Navigate to project**
   ```bash
   cd task
   ```

2. **Install dependencies** (if not already installed)
   ```bash
   pip install django djangorestframework django-cors-headers
   ```

3. **Run migrations**
   ```bash
   python manage.py migrate
   ```

4. **Create superuser** (for admin access)
   ```bash
   python manage.py createsuperuser
   ```

5. **Start development server**
   ```bash
   python manage.py runserver
   ```

6. **Access the application**
   - Web UI: http://localhost:8000
   - Admin: http://localhost:8000/admin
   - API: http://localhost:8000/api/

## 📖 Usage Guide

### Registration & Login
1. Navigate to `/register/` to create a new account
2. Fill in username, email, and password
3. Log in with your credentials
4. You'll be redirected to the dashboard

### Creating Tasks
1. Click "New Task" button
2. Enter task title (required)
3. Add description (optional)
4. Set status (defaults to Pending)
5. Set due date (optional)
6. Click "Create Task"

### Managing Tasks
- **View**: Click "View" on any task card to see details
- **Edit**: Click "Edit" to modify task information
- **Delete**: Click "Delete" and confirm the action
- **Filter**: Use the status filter dropdown to view tasks by status

### Dashboard
- See all your tasks at a glance
- Visual status indicators (Pending, In Progress, Completed)
- Quick action buttons for each task
- Task statistics

## 🔌 API Endpoints

### Authentication
- Register: `POST /api/users/`
- Login: `POST /api-auth/login/`
- Logout: `POST /api-auth/logout/`

### Tasks
- List tasks: `GET /api/tasks/`
- Get task: `GET /api/tasks/{id}/`
- Create task: `POST /api/tasks/`
- Update task: `PUT/PATCH /api/tasks/{id}/`
- Delete task: `DELETE /api/tasks/{id}/`
- Filter by status: `GET /api/tasks/by_status/?status=pending`
- Update status: `PATCH /api/tasks/{id}/update_status/`

### Users
- Get current user: `GET /api/users/`

### Request Example
```bash
# Create a task
curl -X POST http://localhost:8000/api/tasks/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN" \
  -d '{
    "title": "Buy groceries",
    "description": "Milk, bread, eggs",
    "status": "pending",
    "due_date": "2024-09-01"
  }'
```

## 🔐 Security Features

- ✅ CSRF protection on all forms
- ✅ User-specific data filtering
- ✅ Login required for task management
- ✅ Password hashing and validation
- ✅ Secure session management

## 📱 Responsive Design

The application is fully responsive and works on:
- Desktop browsers
- Tablets
- Mobile phones

CSS media queries ensure optimal layout for all screen sizes.

## 🧪 Testing

### Manual Testing Checklist
- [ ] Register new user
- [ ] Login with valid credentials
- [ ] Login with invalid credentials
- [ ] Create task with all fields
- [ ] Create task with required fields only
- [ ] View task list
- [ ] Filter tasks by status
- [ ] View task details
- [ ] Update task information
- [ ] Update task status
- [ ] Delete task
- [ ] Logout
- [ ] Test API endpoints with curl/Postman

## 📊 Model

### Task Model
```python
class Task(models.Model):
    user = ForeignKey(User)  # Task owner
    title = CharField(200)   # Task title
    description = TextField  # Task details
    status = CharField       # pending, in_progress, completed
    due_date = DateField     # Optional due date
    created_at = DateTimeField  # Auto-set
    updated_at = DateTimeField  # Auto-update
```

## 🐛 Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8001
```

### Database Issues
```bash
python manage.py migrate
python manage.py flush  # Warning: deletes all data
```

### Static Files Not Loading
```bash
python manage.py collectstatic
```

## 🎓 Learning Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Django Tutorial](https://docs.djangoproject.com/en/stable/intro/tutorial01/)

## 📝 Future Enhancements

- [ ] WebSocket support for real-time updates
- [ ] Task sharing with other users
- [ ] Task categories/tags
- [ ] Recurring tasks
- [ ] Task notifications/reminders
- [ ] Dark mode
- [ ] File attachments for tasks
- [ ] Task dependencies
- [ ] Team collaboration features

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Built as a learning project for full-stack Django development.

---

**Enjoy managing your tasks! 📋✅**
