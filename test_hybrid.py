#!/usr/bin/env python3
"""Test chatbot with file retrieval."""

import requests
import json
import time

time.sleep(2)

print("🧪 Testing Groq Chatbot with File Retrieval\n")
print("=" * 60 + "\n")

# Test 1: Question about LangChain (should retrieve from files)
print("1️⃣  Question about LangChain (should retrieve from .md files):")
print("-" * 60)
r = requests.post('http://localhost:5000/chat', json={'message': 'What is LangChain?'})
if r.status_code == 200:
    data = r.json()
    answer = data.get('response', 'Error')
    tool = data.get('tool', 'N/A')
    print(f"Tool Used: {tool}")
    print(f"Answer: {answer[:400]}...\n" if len(answer) > 400 else f"Answer: {answer}\n")
else:
    print(f"Error: {r.text}\n")

time.sleep(1)

# Test 2: General knowledge (should use LLM)
print("\n2️⃣  General Knowledge (should use LLM):")
print("-" * 60)
r = requests.post('http://localhost:5000/chat', json={'message': 'What is the capital of France?'})
if r.status_code == 200:
    data = r.json()
    answer = data.get('response', 'Error')
    tool = data.get('tool', 'N/A')
    print(f"Tool Used: {tool}")
    print(f"Answer: {answer[:400]}...\n" if len(answer) > 400 else f"Answer: {answer}\n")
else:
    print(f"Error: {r.text}\n")

time.sleep(1)

# Test 3: Math (should use calculator)
print("\n3️⃣  Math Question (should use Calculator):")
print("-" * 60)
r = requests.post('http://localhost:5000/chat', json={'message': 'What is 25 * 4?'})
if r.status_code == 200:
    data = r.json()
    answer = data.get('response', 'Error')
    tool = data.get('tool', 'N/A')
    print(f"Tool Used: {tool}")
    print(f"Answer: {answer}\n")
else:
    print(f"Error: {r.text}\n")

print("=" * 60)
print("✅ Chatbot Test Complete!")
print("\nNow open: http://localhost:5000")
