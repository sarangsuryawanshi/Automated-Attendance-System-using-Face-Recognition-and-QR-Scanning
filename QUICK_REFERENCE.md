# 🚀 Quick Reference & Cheat Sheet

## Starting the System (2 commands)

```bash
# Terminal 1 - Start Backend (Python)
cd backend
python app.py

# Terminal 2 - Start Frontend (React)
cd attendance-react
npm start
```

Then open: http://localhost:3000

---

## File Structure - Where to Find What

```
WANT TO CHANGE...                          GO TO FILE...
─────────────────────────────────────────────────────────────────
Dashboard appearance                       src/components/Dashboard.js
Face detection logic                       backend/app.py (lines 36-350)
QR code generation                         backend/app.py (lines 305-325)
Face scan UI                               src/components/FaceScan.js
QR scan UI                                 src/components/QRScan.js
Database models                            backend/models.py
API endpoints                              backend/app.py
Navigation menu                            src/App.js
Student list UI                            src/components/Students.js
Attendance viewing                         src/components/Attendance.js
Login screen                               src/components/Login.js
```

---

## Frontend (React) Quick Commands

```bash
# Install dependencies (first time only)
cd attendance-react
npm install

# Start development server
npm start

# Build for production
npm build

# Run tests
npm test

# Format code
npm run format
```

---

## Backend (Python) Quick Commands

```bash
# Install dependencies (first time only)
cd backend
pip install -r requirements.txt

# Run development server
python app.py

# Run tests
python -m pytest

# Database operations
python
>>> from app import db, app
>>> with app.app_context(): db.create_all()
```

---

## React Component Template

**To create new component:**

```javascript
// File: src/components/MyComponent.js
import React, { useState, useEffect } from 'react';
import { Container, Row, Col, Card, Button } from 'react-bootstrap';
import axios from 'axios';

const MyComponent = () => {
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const response = await axios.get('http://localhost:5000/endpoint');
      setData(response.data);
    } catch (error) {
      console.error('Error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <Container className="mt-5">
      <h2>My Component</h2>
      {loading ? <p>Loading...</p> : <p>Content here</p>}
    </Container>
  );
};

export default MyComponent;
```

**Then add to App.js:**
```javascript
import MyComponent from './components/MyComponent';

// In Routes section:
<Route path="/my-component" element={<MyComponent />} />
```

---

## Flask Endpoint Template

**To create new endpoint:**

```python
# Add to backend/app.py (before if __name__ == '__main__')

@app.route('/my-endpoint', methods=['GET', 'POST'])
def my_endpoint():
    """Description of what this endpoint does"""
    try:
        # GET request
        if request.method == 'GET':
            param = request.args.get('param')  # Get query parameter
            
        # POST request
        if request.method == 'POST':
            data = request.json  # Get JSON data
            
        # Do something
        result = "success"
        return jsonify({'success': True, 'data': result}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
```

**Then call from React:**
```javascript
// GET request
const response = await axios.get('http://localhost:5000/my-endpoint?param=value');

// POST request
const response = await axios.post('http://localhost:5000/my-endpoint', {
  key: 'value'
});
```

---

## Styling Quick Reference

### Common Colors:
```javascript
Primary Blue:    '#667eea'
Pink:            '#f093fb'
Teal:            '#11998e'
Red:             '#ff6b6b'
Cyan:            '#00b4db'
Orange:          '#f5576c'
```

### Quick Styles:
```javascript
// Card style
style={{
  background: 'white',
  padding: '2rem',
  borderRadius: '15px',
  boxShadow: '0 10px 30px rgba(0, 0, 0, 0.15)'
}}

// Gradient
style={{
  background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)'
}}

// Hover effect
onMouseEnter={(e) => {
  e.currentTarget.style.transform = 'translateY(-10px)';
  e.currentTarget.style.boxShadow = '0 20px 50px rgba(0, 0, 0, 0.3)';
}}
```

---

## Common Debugging

### Frontend Issues

**Problem: Page shows blank**
- Check browser console (F12 → Console tab)
- Look for red errors
- Check if backend is running

**Problem: API not responding**
```javascript
// Check if backend is running
// Terminal: curl http://localhost:5000/health

// If you see Connection refused:
// 1. Start backend: cd backend && python app.py
// 2. Wait for "Running on http://127.0.0.1:5000"
```

**Problem: Camera not working**
- Check browser permissions
- Try different browser
- Check if camera is in use

**Problem: Styles not showing**
- Clear browser cache: Ctrl+Shift+Delete
- Hard refresh: Ctrl+Shift+R
- Restart npm: Kill terminal and `npm start` again

### Backend Issues

**Problem: ModuleNotFoundError**
```bash
# Solution: Install missing package
pip install package_name
```

**Problem: Port 5000 already in use**
```bash
# Solution: Use different port
python app.py --port 5001
```

**Problem: Database locked**
```bash
# Solution: Delete database and restart
rm instance/attendance.db
python app.py
```

---

## API Testing with Postman

1. **Download:** https://www.postman.com/downloads/
2. **Create Request:**
   - Method: GET/POST/PUT/DELETE
   - URL: http://localhost:5000/endpoint
   - Headers: Key: "Content-Type", Value: "application/json"
   - Body (for POST): Raw JSON

**Example - Get All Students:**
```
Method: GET
URL: http://localhost:5000/students
```

**Example - Add Student:**
```
Method: POST
URL: http://localhost:5000/students
Headers: Content-Type: application/json
Body:
{
  "name": "John Doe",
  "roll_no": "001",
  "email": "john@example.com"
}
```

---

## Key Concepts Explained Simply

### React State
```javascript
// Think of state as "memory" for the component
const [count, setCount] = useState(0);
// count = current value
// setCount = function to change it

// When state changes → component re-renders
setCount(count + 1);  // Re-render happens
```

### React Props
```javascript
// Props = passing data to component (like function parameters)
<Dashboard userRole="admin" />

// Receive in component:
const Dashboard = ({ userRole }) => {
  // Now you can use userRole
}
```

### API Endpoint
```python
# API = way for frontend to talk to backend

@app.route('/hello')         # The URL
def hello():                 # Function to run
    return {'message': 'Hi'} # What to send back

# Frontend calls: http://localhost:5000/hello
# Gets back: {"message": "Hi"}
```

### Database Query
```python
# Get data from database

Student.query.all()                    # Get all students
Student.query.get(1)                   # Get student with id=1
Student.query.filter_by(name='John')   # Get students named John
```

---

## Important Files to Know

```
app.py
├── Main backend code
├── All API endpoints here
└── Where to add new features

models.py
├── Database structure
├── Student model
└── Attendance model

Dashboard.js
├── Main UI page
├── Feature cards
└── System branding

App.js
├── Routes configuration
├── Navigation menu
└── Login logic

requirements.txt
├── Python packages needed
├── Install with: pip install -r requirements.txt

package.json
├── Node packages needed
├── Install with: npm install
```

---

## Environment Setup (One-time)

### Python Setup
```bash
# Check Python is installed
python --version

# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### Node Setup
```bash
# Check Node/NPM installed
node --version
npm --version

# Install dependencies
cd attendance-react
npm install
```

---

## Useful VS Code Extensions

```
1. Python - Microsoft
2. Flask-RESTful - Jesus Rodriguez
3. ES7+ React/Redux/React-Native snippets - dsznajder.es7-react-js-snippets
4. Prettier - Code formatter
5. Thunder Client - API testing (alternative to Postman)
6. SQLite - sqlite3 viewer
7. REST Client - Test API in VS Code
```

---

## HTTP Status Codes Quick Reference

```
200 OK                    ✓ Success
201 Created              ✓ New resource created
400 Bad Request          ✗ Wrong data sent
401 Unauthorized         ✗ Need login
403 Forbidden            ✗ Not allowed
404 Not Found            ✗ Endpoint doesn't exist
500 Server Error         ✗ Backend crashed
503 Service Unavailable  ✗ Server down
```

---

## Git Commands (Version Control)

```bash
# Initialize repository (first time only)
git init

# Check status
git status

# Add all changes
git add .

# Commit changes
git commit -m "Added new feature"

# View history
git log

# Go back to previous version
git checkout <commit-id>
```

---

## Performance Tips

### Frontend Optimization:
```javascript
// Use useCallback to prevent re-renders
const fetchData = useCallback(async () => {
  // fetch code
}, []);

// Use useMemo for expensive calculations
const result = useMemo(() => {
  return expensiveCalculation(data);
}, [data]);
```

### Backend Optimization:
```python
# Add indexes to frequently searched columns
class Student(db.Model):
    name = db.Column(db.String, index=True)

# Use pagination for large datasets
@app.route('/students?page=1&per_page=10')
def get_students():
    students = Student.query.paginate(page=1, per_page=10)
```

---

## Deployment Checklist

- [ ] Change debug mode to False
- [ ] Use production database
- [ ] Set environment variables
- [ ] Build React: `npm run build`
- [ ] Test all features
- [ ] Check error logs
- [ ] Set up HTTPS
- [ ] Configure CORS properly
- [ ] Backup database
- [ ] Monitor system

---

**Keep this handy while developing!** 📋🚀
