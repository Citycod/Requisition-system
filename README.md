# Requisition System

A mobile-responsive, role-based requisition management system built with React.js (frontend) and Python FastAPI (backend).

## Tech Stack

### Frontend
- React.js 18
- Tailwind CSS for mobile-first responsive design
- React Router for navigation
- Axios for API calls
- Lucide React for icons

### Backend
- Python FastAPI
- SQLAlchemy for database ORM
- JWT authentication
- PostgreSQL/SQLite database
- CORS enabled for frontend integration

## Features

- **Role-based access control**: Admin, Manager, Employee roles
- **Mobile-responsive design**: Works seamlessly on all devices
- **Requisition management**: Create, approve, reject requisitions
- **User management**: Role-based user administration
- **Real-time updates**: Live status tracking

## Setup Instructions

### Prerequisites
- Node.js (v16 or higher)
- Python (v3.8 or higher)
- npm or yarn

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
```

3. Activate virtual environment:
```bash
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the backend server:
```bash
python main.py
```

The API will be available at `http://localhost:5000`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The frontend will be available at `http://localhost:3000`

## API Endpoints

- `GET /api/health` - Health check
- `GET /api/users` - Get all users
- `GET /api/users/{id}` - Get specific user
- `GET /api/requisitions` - Get all requisitions
- `POST /api/requisitions` - Create new requisition
- `GET /api/requisitions/{id}` - Get specific requisition

## Development

### Running Both Services

For development, you'll need two terminal windows:

1. Terminal 1: Backend server
```bash
cd backend
python main.py
```

2. Terminal 2: Frontend server
```bash
cd frontend
npm start
```

### Project Structure

```
Requisition-system/
├── frontend/                 # React.js frontend
│   ├── public/              # Static files
│   ├── src/                 # Source code
│   │   ├── components/      # React components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API services
│   │   └── utils/          # Utility functions
│   ├── package.json        # Dependencies
│   └── tailwind.config.js  # Tailwind configuration
├── backend/                 # Python FastAPI backend
│   ├── main.py             # Main application file
│   ├── requirements.txt     # Python dependencies
│   └── .env                # Environment variables
└── README.md               # This file
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.
