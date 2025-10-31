#!/usr/bin/env python3
"""
Backend API Testing Suite for Fight for Vaquita Application
Tests backend server functionality and API endpoints
"""

import requests
import json
import sys
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv('/app/frontend/.env')

# Get backend URL from frontend environment
BACKEND_URL = os.getenv('REACT_APP_BACKEND_URL')
if not BACKEND_URL:
    print("❌ ERROR: REACT_APP_BACKEND_URL not found in frontend/.env")
    sys.exit(1)

print(f"🔗 Testing backend at: {BACKEND_URL}")

class BackendTester:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip('/')
        self.api_url = f"{self.base_url}/api"
        self.session = requests.Session()
        self.session.timeout = 10
        
    def test_root_endpoint(self):
        """Test GET / (root endpoint) - should serve frontend"""
        print("\n📍 Testing Root Endpoint (GET /) - Frontend Serving")
        try:
            response = self.session.get(f"{self.base_url}/")
            print(f"   Status Code: {response.status_code}")
            
            if response.status_code == 200:
                # Root endpoint should serve HTML (frontend), not JSON
                content_type = response.headers.get('content-type', '').lower()
                if 'html' in content_type or '<html' in response.text.lower():
                    print("   ✅ Root endpoint correctly serves frontend HTML")
                    return True
                else:
                    print(f"   ❌ Expected HTML content, got: {content_type}")
                    return False
            else:
                print(f"   ❌ Unexpected status code: {response.status_code}")
                print(f"   Response: {response.text[:200]}...")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"   ❌ Request failed: {str(e)}")
            return False
    
    def test_api_root_endpoint(self):
        """Test GET /api/ (API root endpoint)"""
        print("\n📍 Testing API Root Endpoint (GET /api/)")
        try:
            response = self.session.get(f"{self.api_url}/")
            print(f"   Status Code: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"   Response: {data}")
                expected_message = "Hello World"
                if data.get("message") == expected_message:
                    print("   ✅ Correct response message")
                    return True
                else:
                    print(f"   ❌ Unexpected message. Expected: '{expected_message}', Got: '{data.get('message')}'")
                    return False
            else:
                print(f"   ❌ Unexpected status code: {response.status_code}")
                print(f"   Response: {response.text}")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"   ❌ Request failed: {str(e)}")
            return False
    
    def test_status_get_endpoint(self):
        """Test GET /api/status (get status checks)"""
        print("\n📍 Testing Status GET Endpoint (GET /api/status)")
        try:
            response = self.session.get(f"{self.api_url}/status")
            print(f"   Status Code: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"   Response type: {type(data)}")
                print(f"   Number of status checks: {len(data) if isinstance(data, list) else 'Not a list'}")
                
                if isinstance(data, list):
                    print("   ✅ Returns list of status checks")
                    if len(data) > 0:
                        print(f"   Sample status check: {data[0]}")
                    return True
                else:
                    print(f"   ❌ Expected list, got: {type(data)}")
                    return False
            else:
                print(f"   ❌ Unexpected status code: {response.status_code}")
                print(f"   Response: {response.text}")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"   ❌ Request failed: {str(e)}")
            return False
    
    def test_status_post_endpoint(self):
        """Test POST /api/status (create status check)"""
        print("\n📍 Testing Status POST Endpoint (POST /api/status)")
        
        # Test data
        test_data = {
            "client_name": "Fight for Vaquita Test Client"
        }
        
        try:
            response = self.session.post(
                f"{self.api_url}/status",
                json=test_data,
                headers={"Content-Type": "application/json"}
            )
            print(f"   Status Code: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print(f"   Response: {data}")
                
                # Validate response structure
                required_fields = ["id", "client_name", "timestamp"]
                missing_fields = [field for field in required_fields if field not in data]
                
                if not missing_fields:
                    print("   ✅ All required fields present")
                    if data["client_name"] == test_data["client_name"]:
                        print("   ✅ Client name matches")
                        return True
                    else:
                        print(f"   ❌ Client name mismatch. Expected: '{test_data['client_name']}', Got: '{data.get('client_name')}'")
                        return False
                else:
                    print(f"   ❌ Missing required fields: {missing_fields}")
                    return False
            else:
                print(f"   ❌ Unexpected status code: {response.status_code}")
                print(f"   Response: {response.text}")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"   ❌ Request failed: {str(e)}")
            return False
    
    def test_cors_configuration(self):
        """Test CORS configuration"""
        print("\n📍 Testing CORS Configuration")
        try:
            # Test preflight request
            response = self.session.options(
                f"{self.api_url}/status",
                headers={
                    "Origin": "https://example.com",
                    "Access-Control-Request-Method": "POST",
                    "Access-Control-Request-Headers": "Content-Type"
                }
            )
            print(f"   Preflight Status Code: {response.status_code}")
            
            if response.status_code in [200, 204]:
                cors_headers = {
                    "Access-Control-Allow-Origin": response.headers.get("Access-Control-Allow-Origin"),
                    "Access-Control-Allow-Methods": response.headers.get("Access-Control-Allow-Methods"),
                    "Access-Control-Allow-Headers": response.headers.get("Access-Control-Allow-Headers")
                }
                print(f"   CORS Headers: {cors_headers}")
                
                # Check if CORS allows all origins (*)
                if cors_headers["Access-Control-Allow-Origin"] == "*":
                    print("   ✅ CORS allows all origins")
                    return True
                else:
                    print("   ⚠️  CORS may be restrictive")
                    return True  # Still working, just restrictive
            else:
                print(f"   ❌ CORS preflight failed: {response.status_code}")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"   ❌ CORS test failed: {str(e)}")
            return False
    
    def test_mongodb_connection(self):
        """Test MongoDB connection by creating and retrieving data"""
        print("\n📍 Testing MongoDB Connection")
        
        # First, create a status check
        test_data = {
            "client_name": "MongoDB Connection Test"
        }
        
        try:
            # Create a status check
            post_response = self.session.post(
                f"{self.api_url}/status",
                json=test_data,
                headers={"Content-Type": "application/json"}
            )
            
            if post_response.status_code != 200:
                print(f"   ❌ Failed to create test data: {post_response.status_code}")
                return False
            
            created_data = post_response.json()
            created_id = created_data.get("id")
            
            # Retrieve all status checks
            get_response = self.session.get(f"{self.api_url}/status")
            
            if get_response.status_code != 200:
                print(f"   ❌ Failed to retrieve data: {get_response.status_code}")
                return False
            
            all_data = get_response.json()
            
            # Check if our created data exists
            found_data = None
            for item in all_data:
                if item.get("id") == created_id:
                    found_data = item
                    break
            
            if found_data:
                print(f"   ✅ Data successfully stored and retrieved from MongoDB")
                print(f"   Created ID: {created_id}")
                print(f"   Retrieved data: {found_data}")
                return True
            else:
                print(f"   ❌ Created data not found in database")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"   ❌ MongoDB connection test failed: {str(e)}")
            return False
    
    def run_all_tests(self):
        """Run all backend tests"""
        print("🚀 Starting Backend API Tests for Fight for Vaquita")
        print("=" * 60)
        
        tests = [
            ("Root Endpoint", self.test_root_endpoint),
            ("API Root Endpoint", self.test_api_root_endpoint),
            ("Status GET Endpoint", self.test_status_get_endpoint),
            ("Status POST Endpoint", self.test_status_post_endpoint),
            ("CORS Configuration", self.test_cors_configuration),
            ("MongoDB Connection", self.test_mongodb_connection)
        ]
        
        results = {}
        
        for test_name, test_func in tests:
            try:
                results[test_name] = test_func()
            except Exception as e:
                print(f"   ❌ Test '{test_name}' crashed: {str(e)}")
                results[test_name] = False
        
        # Summary
        print("\n" + "=" * 60)
        print("📊 TEST RESULTS SUMMARY")
        print("=" * 60)
        
        passed = 0
        total = len(results)
        
        for test_name, result in results.items():
            status = "✅ PASS" if result else "❌ FAIL"
            print(f"{status} - {test_name}")
            if result:
                passed += 1
        
        print(f"\n🎯 Overall: {passed}/{total} tests passed")
        
        if passed == total:
            print("🎉 All backend tests PASSED! Backend is stable and ready.")
            return True
        else:
            print("⚠️  Some backend tests FAILED. Check the details above.")
            return False

if __name__ == "__main__":
    tester = BackendTester(BACKEND_URL)
    success = tester.run_all_tests()
    sys.exit(0 if success else 1)