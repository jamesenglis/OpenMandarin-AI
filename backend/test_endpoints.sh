#!/bin/bash
echo "=== Testing OpenMandarin AI Tone Analysis ==="

echo -e "\n1. Testing main endpoint:"
curl -s http://localhost:5000

echo -e "\n\n2. Testing tone analysis:"
curl -s -X POST http://localhost:5000/api/tone/analyze -H "Content-Type: application/json" -d "{}"

echo -e "\n\n3. Testing tone practice:"
curl -s http://localhost:5000/api/tone/practice

echo -e "\n\n4. Testing health:"
curl -s http://localhost:5000/health

echo -e "\n\n✅ All tests completed!"
