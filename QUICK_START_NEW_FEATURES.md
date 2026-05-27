# Quick Start Guide - Enhanced Features

## 🚀 Getting Started

### Step 1: Install Dependencies (if not already done)

#### Backend:
```bash
cd backend
pip install -r requirements.txt
```

#### Frontend:
```bash
cd attendance-react
npm install
```

### Step 2: Start the Backend

```bash
cd backend
python app.py
```

You should see output like:
```
Starting Attendance System Backend...
Face Cascade Loaded: True
Running on http://127.0.0.1:5000
```

### Step 3: Start the Frontend (in new terminal)

```bash
cd attendance-react
npm start
```

The app will open at `http://localhost:3000`

### Step 4: Login

- **Admin Credentials:** username: admin, password: admin
- **Student Credentials:** username: student, password: student

## 📱 New Features Quick Tour

### 1️⃣ Advanced Face Detection (Everyone)

Navigate to **Face Detection** from the navbar:

- **👤 Enroll Mode**: Register a student's face
  - Select student from dropdown
  - Click "Capture & Enroll"
  - Follow quality feedback
  
- **🔍 Recognition Mode**: Identify and mark attendance
  - Click "Capture & Recognize"
  - System will match against enrolled faces
  - Automatic attendance marking

**Pro Tips:**
- ✓ Good lighting is essential
- ✓ Face should be 30-60cm from camera
- ✓ Look directly at camera
- ✓ Remove sunglasses if wearing

### 2️⃣ Generate QR Codes (Admin Only)

Navigate to **Generate QR** from navbar:

#### Individual QR:
1. Select a student from dropdown
2. Click "Generate QR Code"
3. View QR with student details
4. Download or Print

#### Batch QR:
1. Click "Generate All QR Codes"
2. Wait for generation to complete
3. View all QR codes in grid
4. Download individually or all at once

### 3️⃣ Face Scan (Everyone)

Navigate to **Face Scan**:

- Real-time face recognition for attendance
- Supports face enrollment
- Quick and accurate matching

### 4️⃣ QR Scan (Everyone)

Navigate to **QR Scan**:

- Point camera at QR code
- Automatic attendance marking
- Fast and reliable

## 📊 Admin Dashboard Features

Admins can:
- Manage students (add, edit, delete)
- View attendance records
- Generate QR codes in bulk
- Monitor face enrollment status
- View statistics

## 🎯 Common Tasks

### Task: Enroll a Student's Face

1. Go to "Face Detection"
2. Click "Switch to Enroll" (if in recognition mode)
3. Select student from dropdown
4. Position face in camera view
5. Click "Capture & Enroll"
6. Wait for success message
7. Face is now enrolled!

### Task: Generate QR Code for Student

1. Go to "Generate QR" (Admin only)
2. Select student
3. Click "Generate QR Code"
4. Click "Download QR" to save

### Task: Mark Attendance via Face

1. Go to "Face Detection"
2. Ensure "Switch to Recognition" mode
3. Position face in camera
4. Click "Capture & Recognize"
5. If matched: Attendance marked ✓

### Task: Mark Attendance via QR

1. Go to "QR Scan"
2. Click "Start Scanning"
3. Point at QR code
4. System automatically marks attendance

## 📈 Viewing Statistics

### Check Face Enrollment Status:
- Go to "Face Detection"
- See "Detection Stats" on right panel
- View "Enrolled Students" table

### View Daily Attendance:
- Go to "Attendance" (Admin only)
- See all records for today
- Filter by method (Face/QR/Manual)

## 🔧 Troubleshooting

### Face Detection Not Working

**Problem:** Camera shows but no faces detected
**Solution:**
- Increase lighting
- Move closer to camera (30-60cm)
- Remove obstacles (sunglasses, scarves)
- Check browser permissions for camera access

### QR Code Not Scanning

**Problem:** QR code doesn't scan
**Solution:**
- Ensure good lighting
- Hold steady at proper angle
- Check QR code is not damaged
- Try with different QR code

### Backend Not Running

**Problem:** Can't connect to backend
**Solution:**
```bash
# Terminal 1: Check if backend is running
cd backend
python app.py

# Terminal 2: Test API
curl http://localhost:5000/health
```

### Frontend Won't Start

**Problem:** Port 3000 already in use
**Solution:**
```bash
# Use different port
PORT=3001 npm start
```

## 🎓 Advanced Features

### Compare Two Faces
- Backend endpoint: `/compare-faces`
- Compare faces side by side
- Get similarity score
- Useful for verification

### Batch Operations
- Generate all student QR codes at once
- Download all as batch
- Print all for physical records

### Statistics & Reports
- Real-time attendance stats
- Face enrollment metrics
- Success rate tracking
- Attendance by method breakdown

## 📱 API Endpoints Reference

**Face Detection:**
```
POST /face-detect
- Detect faces in image
- Returns face positions and confidence
```

**QR Operations:**
```
GET /students/<id>/qr - Get single QR
GET /qr-batch - Get all QR codes
```

**Statistics:**
```
GET /stats/faces - Face enrollment stats
GET /stats/attendance - Attendance statistics
GET /attendance/today - Today's attendance
```

**Comparison:**
```
POST /compare-faces - Compare two faces
```

## 🎨 UI Tips

- **Click on cards** to navigate to features
- **Hover effects** show interactive elements
- **Color coding** helps identify features
- **Progress bars** show operation status
- **Icons** provide visual context

## 📞 Need Help?

1. **Check the documentation:** See [NEW_FEATURES.md](NEW_FEATURES.md)
2. **Read the console:** Browser console shows detailed errors
3. **Backend logs:** Check terminal running `python app.py`
4. **Test API directly:** Use Postman or curl to test endpoints

## ✅ Verification Checklist

- [ ] Backend running on http://localhost:5000
- [ ] Frontend running on http://localhost:3000
- [ ] Can login as admin
- [ ] Can navigate to all features
- [ ] Camera permissions granted
- [ ] Face detection working
- [ ] QR generation working
- [ ] Attendance marks correctly

## 🎉 You're Ready!

The enhanced attendance system is now ready to use with:
- ✓ Advanced face detection
- ✓ QR code generation
- ✓ Real-time attendance marking
- ✓ Statistics & analytics
- ✓ Multi-method tracking

**Enjoy!** 🚀

---

**Questions?** Check [NEW_FEATURES.md](NEW_FEATURES.md) for detailed documentation.
