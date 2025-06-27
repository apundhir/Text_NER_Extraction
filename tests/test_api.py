#!/usr/bin/env python3
"""
Test client for the Text NER Extraction API.
"""
import requests
import json
import time
import sys
from typing import Dict, Any, Optional
from urllib.parse import urljoin

# Configuration
BASE_URL = "http://localhost:8000"
TIMEOUT = 30
API_BASE = f"{BASE_URL}/api/v1"

# Test data
TEST_TEXT = "My name is Wolfgang and I live in Berlin. I work at Google in California."
TEST_TEXTS = [
    "Apple Inc. is headquartered in Cupertino, California.",
    "Barack Obama was the 44th President of the United States.",
    "The Eiffel Tower is located in Paris, France."
]


class APITestClient:
    """Test client for the WikiNEuRal NER API."""
    
    def __init__(self, base_url: str = BASE_URL, timeout: int = TIMEOUT):
        """Initialize the test client."""
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
    
    def _make_request(
        self, 
        method: str, 
        endpoint: str, 
        data: Optional[Dict[str, Any]] = None,
        params: Optional[Dict[str, Any]] = None
    ) -> requests.Response:
        """Make an HTTP request."""
        url = urljoin(self.base_url, endpoint)
        
        try:
            if method.upper() == "GET":
                response = self.session.get(url, params=params, timeout=self.timeout)
            elif method.upper() == "POST":
                response = self.session.post(
                    url, 
                    json=data, 
                    headers={"Content-Type": "application/json"},
                    timeout=self.timeout
                )
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            return response
            
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            return None
    
    def test_health(self) -> bool:
        """Test the health endpoint."""
        print("Health Check:")
        print("-" * 30)
        print("Testing health endpoint...")
        
        response = self._make_request("GET", "/health")
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            health_data = response.json()
            print(f"Health: {health_data}")
            print("PASSED")
            return True
        else:
            print(f"FAILED: {response.text}")
            return False
    
    def test_root(self) -> bool:
        """Test the root endpoint."""
        print("\nRoot Endpoint:")
        print("-" * 30)
        print("Testing root endpoint...")
        
        response = self._make_request("GET", "/")
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            root_data = response.json()
            print(f"Root: {root_data}")
            print("PASSED")
            return True
        else:
            print(f"FAILED: {response.text}")
            return False
    
    def test_supported_languages(self) -> bool:
        """Test the supported languages endpoint."""
        print("\nSupported Languages:")
        print("-" * 30)
        print("Testing supported languages endpoint...")
        
        response = self._make_request("GET", "/api/v1/supported-languages")
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            languages = response.json()
            print(f"Supported languages: {languages}")
            print("PASSED")
            return True
        else:
            print(f"FAILED: {response.text}")
            return False
    
    def test_analyze(self) -> bool:
        """Test the analyze endpoint."""
        print("\nAnalyze Text:")
        print("-" * 30)
        print(f"Testing analyze endpoint with text: '{TEST_TEXT[:50]}{'...' if len(TEST_TEXT) > 50 else ''}'")
        
        data = {
            "text": TEST_TEXT,
            "confidence_threshold": 0.5
        }
        
        response = self._make_request("POST", "/api/v1/analyze", data=data)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            entities = result.get("entities", [])
            processing_time = result.get("processing_time", 0)
            
            print(f"Found {len(entities)} entities in {processing_time:.3f}s")
            for entity in entities:
                print(f"  • {entity['text']} ({entity['entity_group']}) - {entity['score']:.3f}")
            
            print("PASSED")
            return True
        else:
            print(f"FAILED: {response.text}")
            return False
    
    def test_batch_analyze(self) -> bool:
        """Test the batch analyze endpoint."""
        print("\nBatch Analyze:")
        print("-" * 30)
        print(f"Testing batch analyze endpoint with {len(TEST_TEXTS)} texts...")
        
        data = {
            "texts": TEST_TEXTS,
            "confidence_threshold": 0.5
        }
        
        response = self._make_request("POST", "/api/v1/analyze/batch", data=data)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            results = result.get("results", [])
            total_time = result.get("total_processing_time", 0)
            
            print(f"Processed {len(results)} texts in {total_time:.3f}s")
            for i, text_result in enumerate(results):
                entity_count = len(text_result.get("entities", []))
                print(f"  Text {i+1}: {entity_count} entities")
            
            print("PASSED")
            return True
        else:
            print(f"FAILED: {response.text}")
            return False
    
    def test_extract_persons(self) -> bool:
        """Test the extract persons endpoint."""
        print("\nExtract Persons:")
        print("-" * 30)
        print("Testing extract persons endpoint...")
        
        params = {
            "text": TEST_TEXT,
            "confidence_threshold": 0.5
        }
        
        response = self._make_request("GET", "/api/v1/entities/persons", params=params)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            persons = result.get("persons", [])
            print(f"Found {len(persons)} persons: {persons}")
            print("PASSED")
            return True
        else:
            print(f"FAILED: {response.text}")
            return False
    
    def test_extract_locations(self) -> bool:
        """Test the extract locations endpoint."""
        print("\nExtract Locations:")
        print("-" * 30)
        print("Testing extract locations endpoint...")
        
        params = {
            "text": TEST_TEXT,
            "confidence_threshold": 0.5
        }
        
        response = self._make_request("GET", "/api/v1/entities/locations", params=params)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            locations = result.get("locations", [])
            print(f"Found {len(locations)} locations: {locations}")
            print("PASSED")
            return True
        else:
            print(f"FAILED: {response.text}")
            return False
    
    def test_extract_organizations(self) -> bool:
        """Test the extract organizations endpoint."""
        print("\nExtract Organizations:")
        print("-" * 30)
        print("Testing extract organizations endpoint...")
        
        params = {
            "text": TEST_TEXT,
            "confidence_threshold": 0.5
        }
        
        response = self._make_request("GET", "/api/v1/entities/organizations", params=params)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            organizations = result.get("organizations", [])
            print(f"Found {len(organizations)} organizations: {organizations}")
            print("PASSED")
            return True
        else:
            print(f"FAILED: {response.text}")
            return False
    
    def run_all_tests(self) -> bool:
        """Run all tests."""
        print("Text NER Extraction API Test Client")
        print("=" * 50)
        print()
        
        tests = [
            self.test_health,
            self.test_root,
            self.test_supported_languages,
            self.test_analyze,
            self.test_batch_analyze,
            self.test_extract_persons,
            self.test_extract_locations,
            self.test_extract_organizations
        ]
        
        passed = 0
        total = len(tests)
        
        for test in tests:
            try:
                if test():
                    passed += 1
            except Exception as e:
                print(f"ERROR: {e}")
        
        print(f"\nTest Results: {passed}/{total} tests passed")
        if passed == total:
            print("All tests completed successfully!")
        else:
            print(f"{total - passed} tests failed!")
        
        print(f"\nAPI Documentation available at: {self.base_url}/docs")
        return passed == total


def main():
    """Main function."""
    client = APITestClient()
    
    try:
        success = client.run_all_tests()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\nTest interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"Test error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main() 