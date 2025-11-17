# 🚀 Quick Start Guide

## Step 1: Environment Setup

1. Copy `.env.example` to `.env` in the root directory:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and set:
   - `MONGO_URI` - Your MongoDB connection string
   - `JWT_SECRET` - A secure random string for JWT signing
   - Other values as needed

## Step 2: Install Dependencies

### Backend
```bash
cd server
npm install
```

### Frontend
```bash
cd client
npm install
```

### ML Service
```bash
cd ml
pip install -r requirements.txt
```

## Step 3: Start Services

You need **3 terminal windows**:

### Terminal 1: ML Service
```bash
cd ml
python app.py
```
Should see: "Application startup complete" on port 5001

### Terminal 2: Backend Server
```bash
cd server
npm run dev
```
Should see: "🚀 Server running on port 5000" and "✅ MongoDB connected successfully"

### Terminal 3: Frontend
```bash
cd client
npm run dev
```
Should see: "Local: http://localhost:5173"

## Step 4: Access the Application

1. Open http://localhost:5173 in your browser
2. Create an account (choose "admin" role to add hospitals)
3. Start adding hospitals and submitting feedback!

## 🔧 Troubleshooting

### MongoDB Connection Error
- Make sure MongoDB is running locally, or
- Update `MONGO_URI` in `.env` to your MongoDB Atlas connection string

### ML API Not Responding
- Check that the ML service is running on port 5001
- Verify `ML_API_URL` in `.env` matches the ML service URL

### CORS Errors
- Ensure `CLIENT_URL` in `.env` matches your frontend URL (default: http://localhost:5173)

## 📝 Default Admin Account

After starting the server, you can:
1. Go to `/signup`
2. Create an account with role "admin"
3. Use this account to add hospitals

## 🎯 Next Steps

- Add hospitals via the "Add Hospital" page (admin only)
- Browse hospitals on the home page
- Submit feedback on hospital detail pages
- View analytics in the dashboard

