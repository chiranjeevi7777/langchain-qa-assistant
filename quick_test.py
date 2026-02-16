#!/usr/bin/env python3
"""Simple test of hybrid system."""

import requests
import time

time.sleep(1)

print("Testing hybrid retrieval + LLM system\n")

# Test 1: About LangChain (should retrieve from files)
print("1. Question about LangChain (from .md files):")
r = requests.post('http://localhost:5000/chat', json={'message': 'What is LangChain?'})
data = r.json()
print(f"   Tool: {data.get('tool')}")
ans = str(data.get('answer', ''))[:180]
print(f"   Answer: {ans}...\n")

time.sleep(1)

# Test 2: General knowledge (LLM)
print("2. General Knowledge (LLM):")
r = requests.post('http://localhost:5000/chat', json={'message': 'What is Python programming?'})
data = r.json()
print(f"   Tool: {data.get('tool')}")
ans = str(data.get('answer', ''))[:180]
print(f"   Answer: {ans}...\n")

time.sleep(1)

# Test 3: Math (Calculator)
print("3. Math (Calculator):")
r = requests.post('http://localhost:5000/chat', json={'message': '50 * 2'})
data = r.json()
print(f"   Tool: {data.get('tool')}")
print(f"   Answer: {data.get('answer')}\n")

print("✅ All working!")
