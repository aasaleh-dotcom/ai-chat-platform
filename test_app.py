#!/usr/bin/env python3
"""
Test script for Local AI Chat Platform
Tests all major functionality of the application
"""

import requests
import json
import time
import sys

BASE_URL = "http://localhost:8000"
TIMEOUT = 5

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'

def print_test(name, status, message=""):
    symbol = f"{Colors.GREEN}✓{Colors.END}" if status else f"{Colors.RED}✗{Colors.END}"
    print(f"{symbol} {name}")
    if message:
        print(f"  {Colors.YELLOW}→{Colors.END} {message}")

def test_health():
    """Test API health endpoint"""
    print(f"\n{Colors.BLUE}Testing Health Endpoint{Colors.END}")
    try:
        response = requests.get(f"{BASE_URL}/api/health", timeout=TIMEOUT)
        data = response.json()
        
        print_test("Health Check", response.status_code == 200)
        print_test("API Status", data.get("status") == "ok", f"Status: {data.get('status')}")
        print_test("Ollama Detection", True, f"Ollama Running: {data.get('ollama_running')}")
        
        return True
    except Exception as e:
        print_test("Health Check", False, str(e))
        return False

def test_conversations():
    """Test conversation management"""
    print(f"\n{Colors.BLUE}Testing Conversation Management{Colors.END}")
    
    try:
        # Create conversation
        response = requests.post(f"{BASE_URL}/api/conversations", timeout=TIMEOUT)
        create_status = response.status_code == 200
        print_test("Create Conversation", create_status)
        
        if not create_status:
            return False
        
        conv_data = response.json()
        conv_id = conv_data.get("id")
        print_test("Conversation ID", conv_id is not None, f"ID: {conv_id}")
        
        # Get conversations
        response = requests.get(f"{BASE_URL}/api/conversations", timeout=TIMEOUT)
        list_status = response.status_code == 200
        print_test("List Conversations", list_status)
        
        conversations = response.json()
        print_test("Conversations Found", len(conversations) > 0, f"Count: {len(conversations)}")
        
        # Get specific conversation
        response = requests.get(f"{BASE_URL}/api/conversations/{conv_id}", timeout=TIMEOUT)
        get_status = response.status_code == 200
        print_test("Get Conversation", get_status)
        
        if get_status:
            conv_detail = response.json()
            print_test("Conversation Detail", "conversation" in conv_detail)
            print_test("Messages Array", "messages" in conv_detail)
        
        # Update conversation
        response = requests.put(
            f"{BASE_URL}/api/conversations/{conv_id}",
            json={"title": "Test Conversation"},
            timeout=TIMEOUT
        )
        update_status = response.status_code == 200
        print_test("Update Conversation", update_status)
        
        return conv_id
    except Exception as e:
        print_test("Conversation Management", False, str(e))
        return None

def test_messages(conv_id):
    """Test message management"""
    print(f"\n{Colors.BLUE}Testing Message Management{Colors.END}")
    
    if not conv_id:
        print_test("Message Tests", False, "No conversation ID")
        return False
    
    try:
        # Get messages (should be empty)
        response = requests.get(
            f"{BASE_URL}/api/conversations/{conv_id}/messages",
            timeout=TIMEOUT
        )
        get_status = response.status_code == 200
        print_test("Get Messages", get_status)
        
        if get_status:
            messages = response.json().get("messages", [])
            print_test("Empty Messages", len(messages) == 0, f"Count: {len(messages)}")
        
        return True
    except Exception as e:
        print_test("Message Management", False, str(e))
        return False

def test_settings():
    """Test model settings"""
    print(f"\n{Colors.BLUE}Testing Model Settings{Colors.END}")
    
    try:
        # Get settings
        response = requests.get(f"{BASE_URL}/api/settings", timeout=TIMEOUT)
        get_status = response.status_code == 200
        print_test("Get Settings", get_status)
        
        if get_status:
            settings = response.json()
            print_test("Model Name", "model_name" in settings, f"Model: {settings.get('model_name')}")
            print_test("Temperature", "temperature" in settings, f"Temp: {settings.get('temperature')}")
            print_test("Max Tokens", "max_tokens" in settings, f"Tokens: {settings.get('max_tokens')}")
            print_test("System Prompt", "system_prompt" in settings)
        
        # Update settings
        new_settings = {
            "model_name": "mistral",
            "temperature": 0.8,
            "max_tokens": 1024,
            "system_prompt": "Test prompt"
        }
        response = requests.put(
            f"{BASE_URL}/api/settings",
            json=new_settings,
            timeout=TIMEOUT
        )
        update_status = response.status_code == 200
        print_test("Update Settings", update_status)
        
        return True
    except Exception as e:
        print_test("Settings Management", False, str(e))
        return False

def test_frontend():
    """Test frontend serving"""
    print(f"\n{Colors.BLUE}Testing Frontend{Colors.END}")
    
    try:
        response = requests.get(f"{BASE_URL}/", timeout=TIMEOUT)
        serve_status = response.status_code == 200
        print_test("Serve Frontend", serve_status)
        
        if serve_status:
            html_content = response.text
            print_test("HTML Content", "<!DOCTYPE html>" in html_content)
            print_test("Chat UI", "messagesContainer" in html_content)
            print_test("Settings Modal", "settingsModal" in html_content)
            print_test("Arabic Support", "dir=\"rtl\"" in html_content)
        
        return True
    except Exception as e:
        print_test("Frontend", False, str(e))
        return False

def test_database():
    """Test database functionality"""
    print(f"\n{Colors.BLUE}Testing Database{Colors.END}")
    
    try:
        import sqlite3
        import os
        
        db_path = "chat_data.db"
        exists = os.path.exists(db_path)
        print_test("Database File", exists, f"Path: {db_path}")
        
        if exists:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Check tables
            cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
            tables = [row[0] for row in cursor.fetchall()]
            
            print_test("Conversations Table", "conversations" in tables)
            print_test("Messages Table", "messages" in tables)
            print_test("Model Settings Table", "modelSettings" in tables)
            
            # Check data
            cursor.execute("SELECT COUNT(*) FROM conversations")
            conv_count = cursor.fetchone()[0]
            print_test("Conversation Records", True, f"Count: {conv_count}")
            
            conn.close()
        
        return True
    except Exception as e:
        print_test("Database", False, str(e))
        return False

def main():
    """Run all tests"""
    print(f"\n{Colors.BLUE}{'='*50}{Colors.END}")
    print(f"{Colors.BLUE}Local AI Chat Platform - Test Suite{Colors.END}")
    print(f"{Colors.BLUE}{'='*50}{Colors.END}")
    
    # Check if server is running
    try:
        requests.get(f"{BASE_URL}/api/health", timeout=TIMEOUT)
    except:
        print(f"\n{Colors.RED}✗ Server is not running!{Colors.END}")
        print(f"  Start the server with: python app.py")
        sys.exit(1)
    
    # Run tests
    results = []
    results.append(("Health", test_health()))
    conv_id = test_conversations()
    results.append(("Conversations", conv_id is not None))
    results.append(("Messages", test_messages(conv_id)))
    results.append(("Settings", test_settings()))
    results.append(("Frontend", test_frontend()))
    results.append(("Database", test_database()))
    
    # Summary
    print(f"\n{Colors.BLUE}{'='*50}{Colors.END}")
    print(f"{Colors.BLUE}Test Summary{Colors.END}")
    print(f"{Colors.BLUE}{'='*50}{Colors.END}")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        symbol = f"{Colors.GREEN}✓{Colors.END}" if result else f"{Colors.RED}✗{Colors.END}"
        print(f"{symbol} {name}")
    
    print(f"\n{Colors.BLUE}Result: {passed}/{total} tests passed{Colors.END}")
    
    if passed == total:
        print(f"{Colors.GREEN}All tests passed! ✓{Colors.END}\n")
        return 0
    else:
        print(f"{Colors.RED}Some tests failed!{Colors.END}\n")
        return 1

if __name__ == "__main__":
    sys.exit(main())
