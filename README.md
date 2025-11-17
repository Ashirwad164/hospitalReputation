# 🏥 Hospital Insight - AI-Powered Hospital Rating Platform

A full-stack web application that allows users to view, search, and rate hospitals using an AI-powered rating system.

## 🚀 Features

- **Hospital Search & Discovery**: Browse and search hospitals by name or location
- **AI-Powered Ratings**: ML model calculates hospital ratings from user feedback
- **User Authentication**: JWT-based authentication with role-based access (user/admin)
- **Feedback System**: Submit detailed feedback with 6 key parameters (sliders 1-5)
- **Admin Dashboard**: Hospital admins can add hospitals and view analytics
- **User Dashboard**: Users can view their submitted feedbacks

## 🛠️ Tech Stack

### Frontend
- React 18 + TypeScript
- Tailwind CSS
- React Router DOM
- Axios

### Backend
- Node.js + Express + TypeScript
- MongoDB (Mongoose ODM)
- JWT Authentication (HttpOnly cookies)
- bcryptjs for password hashing

### ML Service
- Python + FastAPI
- Weighted average rating model

## 📁 Project Structure

```
hospital-insight/
├── client/                 # React Frontend
│   ├── src/
│   │   ├── components/     # Reusable components
│   │   ├── pages/          # Page components
│   │   ├── context/        # Auth context
│   │   ├── api/            # API configuration
│   │   ├── App.tsx
│   │   └── main.tsx
│   └── package.json
├── server/                 # Node.js Backend
│   ├── src/
│   │   ├── models/         # MongoDB models
│   │   ├── routes/         # API routes
│   │   ├── controllers/    # Route controllers
│   │   ├── middlewares/    # Auth middleware
│   │   ├── utils/          # Utilities
│   │   ├── config/         # Database config
│   │   └── server.ts
│   └── package.json
├── ml/                     # ML Microservice
│   ├── model.py
│   ├── predict.py
│   ├── app.py
│   └── requirements.txt
├── .env.example
└── README.md
```

## 🚦 Getting Started

### Prerequisites

- Node.js (v18 or higher)
- MongoDB (local or MongoDB Atlas)
- Python 3.8+ (for ML service)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd hospital-insight
   ```

2. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your MongoDB URI and JWT secret
   ```

3. **Install backend dependencies**
   ```bash
   cd server
   npm install
   ```

4. **Install frontend dependencies**
   ```bash
   cd ../client
   npm install
   ```

5. **Set up ML service**
   ```bash
   cd ../ml
   pip install -r requirements.txt
   ```

### Running the Application

1. **Start MongoDB** (if running locally)
   ```bash
   mongod
   ```

2. **Start the ML service** (Terminal 1)
   ```bash
   cd ml
   python app.py
   # Or: uvicorn app:app --host 0.0.0.0 --port 5001
   ```

3. **Start the backend server** (Terminal 2)
   ```bash
   cd server
   npm run dev
   ```

4. **Start the frontend** (Terminal 3)
   ```bash
   cd client
   npm run dev
   ```

5. **Open your browser**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:5000
   - ML API: http://localhost:5001

## 🔐 Authentication

- **User Registration**: `/signup` - Create account (user or admin role)
- **User Login**: `/login` - Sign in with email and password
- **JWT Token**: Stored in HttpOnly cookie for security

## 📊 API Endpoints

### Auth
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `POST /api/auth/logout` - Logout user
- `GET /api/auth/me` - Get current user

### Hospitals
- `GET /api/hospitals` - Get all hospitals (with optional search query)
- `GET /api/hospitals/:id` - Get hospital by ID
- `POST /api/hospitals` - Add hospital (admin only)

### Feedback
- `POST /api/feedback` - Submit feedback (authenticated)
- `GET /api/feedback/hospital/:hospitalId` - Get feedbacks for hospital
- `GET /api/feedback/user` - Get user's feedbacks

## 🤖 ML Model

The ML service uses a weighted average formula:

```
rating = 0.25*cleanliness + 0.2*staffBehavior + 0.15*availability 
       + 0.15*equipment + 0.15*amenities + 0.1*affordability
```

Input: JSON with 6 parameters (1-5 scale)
Output: `{ "predicted_rating": 4.3 }`

## 🎨 UI Theme

- **Primary Color**: Blue (#2563EB)
- **Accent Color**: Teal (#14B8A6)
- **Background**: Light Gray (#F3F4F6)
- **Font**: Inter
- **Design**: Rounded corners (rounded-2xl), soft shadows, hover animations

## 📝 Environment Variables

```env
MONGO_URI=mongodb://localhost:27017/hospital-insight
JWT_SECRET=your-secret-key
ML_API_URL=http://localhost:5001/predict
PORT=5000
CLIENT_URL=http://localhost:5173
NODE_ENV=development
```

## 🚀 Deployment

The project is structured for easy deployment on Google Cloud Platform:

1. **Frontend**: Deploy to Cloud Run or App Engine
2. **Backend**: Deploy to Cloud Run
3. **ML Service**: Deploy to Cloud Run
4. **Database**: Use MongoDB Atlas

## 📄 License

This project is open source and available under the MIT License.

## 👥 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

# hospitalReputation
