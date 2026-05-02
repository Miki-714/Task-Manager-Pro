# 🚀 Task Manager Pro: Command Center

**Task Manager Pro** is a robust, data-driven task management ecosystem built with Django. It bridges the gap between simple to-do lists and high-level project oversight, offering a sophisticated "Command Center" for administrators and a streamlined, focused interface for team members.

---

## 💎 Project Overview
This project was designed to solve the problem of "data blindness" in task management. By utilizing a **local-first analytics engine**, the system provides instant visual feedback on team productivity, task distribution, and project bottlenecks without relying on external internet connectivity.

## 🔑 Authentication & Role Architecture
The system uses a strict **Bi-Level Access Control** model:

### 1. The Admin "Command Center" (Staff Only)
Designed for managers to oversee the entire organization.
*   **Global Visibility**: View all tasks across the entire team.
*   **Advanced Analytics**: Access to the 5-point visualization suite (Mixed, Radar, Polar, etc.).
*   **User Management**: Ability to archive/restore users and monitor workload balance.
*   **Governance**: Permission to create, edit, soft-delete, and permanently purge tasks.

### 2. The User Workspace (Standard Users)
A focused, distraction-free environment for individual contributors.
*   **Personal Task Queue**: View only tasks assigned specifically to the logged-in user.
*   **Progress Tracking**: Simple status updates to move tasks from "Todo" to "Completed."
*   **Profile Security**: Independent management of personal credentials and contact info.

---

## 📊 Analytics & Visualization Suite
The dashboard leverages a locally hosted **Chart.js (v4.4.0)** engine to render five critical data views:
*   **Performance Overview**: A mixed-type chart (Bar + Line) comparing current task volumes against historical averages.
*   **Task Composition**: A doughnut chart with a central "Total Count" summary for immediate ratio analysis.
*   **Status Profile**: A Radar (Spider) chart visualizing the balance of the current workflow.
*   **Volume Density**: A Polar Area chart that highlights which status (e.g., "In Progress") is consuming the most resources.
*   **Complexity Matrix**: A Bubble chart representing task density and workload depth.

---

## 🛠️ Technical Specifications

### **Backend Core**
*   **Framework**: Django 4.2+
*   **Authentication**: Django Contrib Auth (Extended with custom staff-check logic)
*   **Data Processing**: Python `json` and `Django Aggregation` (Count, Annotate) for real-time chart injection.

### **Frontend & UI**
*   **Styling**: Tailwind CSS (Utilizing a modern `rounded-[2.5rem]` aesthetic).
*   **Icons/Visuals**: Heroicons (integrated via SVG).
*   **Offline Support**: Localized `chart.umd.min.js` to prevent `ERR_CONNECTION_TIMED_OUT` in restricted environments.

---

## 📥 Installation & Local Deployment

### 1. Environment Setup
```bash
git clone https://github.com/yourusername/task-manager-pro.git
cd task-manager-pro
python -m venv venv
# Windows: venv\Scripts\activate | Mac: source venv/bin/activate
pip install django
```

### 2. Database & Superuser
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser  # Create your Admin account here
```

### 3. Static Asset Integration
To ensure charts render correctly, you must collect the local JS library:
```bash
python manage.py collectstatic
# Type 'yes' when prompted
```

### 4. Launch
```bash
python manage.py runserver
```

---

## 🛡️ Key Security Features
*   **@login_required**: Every view is shielded from unauthenticated access.
*   **Soft Delete Logic**: Tasks are never accidentally lost; they are moved to an `is_deleted` state for admin review.
*   **CSRF Protection**: All task updates and status changes are protected against cross-site request forgery.
*   **Server-Side Validation**: All profile and task edits are validated on the backend to ensure data integrity.