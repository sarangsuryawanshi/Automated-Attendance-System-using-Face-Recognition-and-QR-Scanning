#!/usr/bin/env python3
"""
Comprehensive test script for the Attendance System
Tests all API endpoints and verifies database integration
"""

import requests
import json
import os
import cv2
import numpy as np
import base64
from io import BytesIO

BASE_URL = 'http://localhost:5000'

def test_health():
    """Test health check endpoint"""
    print("Testing /health endpoint...")
    response = requests.get(f'{BASE_URL}/health')
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200

def test_get_students():
    """Test GET /students endpoint"""
    print("\nTesting GET /students endpoint...")
    response = requests.get(f'{BASE_URL}/students')
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Students found: {len(data)}")
    if data:
        print(f"First student: {json.dumps(data[0], indent=2)}")
    return response.status_code == 200

def test_add_student():
    """Test POST /students endpoint"""
    print("\nTesting POST /students endpoint...")
    student_data = {
        'name': 'Test Student',
        'roll_no': '99999',
        'email': 'test@example.com'
    }
    response = requests.post(f'{BASE_URL}/students', json=student_data)
    print(f"Status: {response.status_code}")
    if response.status_code == 201:
        student = response.json()
        print(f"Added student: {json.dumps(student, indent=2)}")
        return student
    else:
        print(f"Error: {response.json()}")
        return None

def test_face_enrollment(student_id):
    """Test /enroll-face endpoint"""
    print(f"\nTesting POST /enroll-face/{student_id} endpoint...")
    
    # Create a simple test image with a face-like pattern
    img = np.zeros((300, 400, 3), dtype=np.uint8)
    # Draw some circles to simulate a face pattern
    cv2.circle(img, (150, 120), 20, (200, 200, 200), -1)  # Left eye
    cv2.circle(img, (250, 120), 20, (200, 200, 200), -1)  # Right eye
    cv2.ellipse(img, (200, 200), (50, 60), 0, 0, 360, (150, 150, 150), -1)  # Face shape
    
    # Encode image to bytes
    _, img_encoded = cv2.imencode('.jpg', img)
    
    # Create FormData
    files = {'image': ('test_face.jpg', img_encoded.tobytes(), 'image/jpeg')}
    response = requests.post(f'{BASE_URL}/enroll-face/{student_id}', files=files)
    
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200

def test_mark_attendance(student_id):
    """Test POST /attendance endpoint"""
    print(f"\nTesting POST /attendance endpoint for student {student_id}...")
    attendance_data = {
        'student_id': student_id,
        'method': 'manual'
    }
    response = requests.post(f'{BASE_URL}/attendance', json=attendance_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 201

def test_get_attendance():
    """Test GET /attendance endpoint"""
    print("\nTesting GET /attendance endpoint...")
    response = requests.get(f'{BASE_URL}/attendance')
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Attendance records found: {len(data)}")
    if data:
        print(f"First record: {json.dumps(data[0], indent=2)}")
    return response.status_code == 200

def test_update_student(student_id):
    """Test PUT /students/<id> endpoint"""
    print(f"\nTesting PUT /students/{student_id} endpoint...")
    update_data = {
        'name': 'Updated Test Student',
        'email': 'updated@example.com'
    }
    response = requests.put(f'{BASE_URL}/students/{student_id}', json=update_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.status_code == 200

def test_delete_student(student_id):
    """Test DELETE /students/<id> endpoint"""
    print(f"\nTesting DELETE /students/{student_id} endpoint...")
    response = requests.delete(f'{BASE_URL}/students/{student_id}')
    print(f"Status: {response.status_code}")
    if response.text:
        print(f"Response: {response.json()}")
    else:
        print("Student deleted successfully")
    return response.status_code == 200

def main():
    print("=" * 60)
    print("ATTENDANCE SYSTEM - COMPREHENSIVE TEST SUITE")
    print("=" * 60)
    
    results = {}
    
    # Test health check
    results['health'] = test_health()
    
    # Test student endpoints
    results['get_students'] = test_get_students()
    
    new_student = test_add_student()
    results['add_student'] = new_student is not None
    
    if new_student:
        student_id = new_student['id']
        
        # Test face enrollment
        results['enroll_face'] = test_face_enrollment(student_id)
        
        # Test attendance marking
        results['mark_attendance'] = test_mark_attendance(student_id)
        
        # Test update student
        results['update_student'] = test_update_student(student_id)
    
    # Test get attendance
    results['get_attendance'] = test_get_attendance()
    
    # Clean up - delete test student if it was created
    if new_student:
        results['delete_student'] = test_delete_student(student_id)
    
    # Print summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    for test_name, passed in results.items():
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{test_name:20} {status}")
    
    total_passed = sum(1 for v in results.values() if v)
    total_tests = len(results)
    print(f"\nTotal: {total_passed}/{total_tests} tests passed")
    
    if total_passed == total_tests:
        print("\n✓ All tests passed! System is working correctly.")
    else:
        print("\n✗ Some tests failed. Please check the errors above.")

if __name__ == '__main__':
    main()
