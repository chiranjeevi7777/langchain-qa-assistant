#!/usr/bin/env python3
"""Quick test of Groq integration."""

import requests
import json
import time

# Ensure API has time to start
time.sleep(1)

print("🧪 Testing Groq Chatbot Integration...\n")

# Test 1: Health check
print("1️⃣  Health Check:")
try:
    r = requests.get("http://localhost:5000/health")
    print(f"   ✅ Status: {r.status_code}")
    print(f"   Response: {r.text}\n")
except Exception as e:
    print(f"   ❌ Error: {e}\n")

# Test 2: Simple chat
print("2️⃣  Chat Test (Math - Calculator):")
try:
    payload = {"message": "What is 10 * 5?"}
    r = requests.post("http://localhost:5000/chat", json=payload)
    if r.status_code == 200:
        data = r.json()
        print(f"   ✅ Response: {data.get('response', 'No response')}")
        print(f"   Tool Used: {data.get('tool', 'N/A')}\n")
    else:
        print(f"   ❌ Status {r.status_code}: {r.text}\n")
except Exception as e:
    print(f"   ❌ Error: {e}\n")

# Test 3: General knowledge (LLM)
print("3️⃣  Chat Test (General Knowledge):")
try:
    payload = {"message": "What is Groq?"}
    r = requests.post("http://localhost:5000/chat", json=payload)
    if r.status_code == 200:
        data = r.json()
        ans = data.get('response', 'No response')[:100]  # First 100 chars
        print(f"   ✅ Response: {ans}...")
        print(f"   Tool Used: {data.get('tool', 'N/A')}\n")
    else:
        print(f"   ❌ Status {r.status_code}: {r.text}\n")
except Exception as e:
    print(f"   ❌ Error: {e}\n")

# Test 4: Check memory
print("4️⃣  Memory Check:")
try:
    r = requests.get("http://localhost:5000/memory")
    if r.status_code == 200:
        data = r.json()
        exchanges = data.get('exchanges', [])
        print(f"   ✅ Total exchanges: {len(exchanges)}")
        if exchanges:
            last = exchanges[-1]
            print(f"   Last Q: {last.get('question', 'N/A')[:50]}...")
            print(f"   Last A: {last.get('answer', 'N/A')[:50]}...")
        print()
    else:
        print(f"   ❌ Status {r.status_code}: {r.text}\n")
except Exception as e:
    print(f"   ❌ Error: {e}\n")

print("✨ Groq Integration Test Complete!")
