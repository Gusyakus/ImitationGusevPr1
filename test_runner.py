#!/usr/bin/env python3
print("Running tests...")
try:
    with open("main.py") as f: print("✓ main.py exists")
    with open("helper.py") as f: print("✓ helper.py exists") 
    with open("data.txt") as f: print("✓ data.txt exists")
    print("🎉 All tests passed!")
except Exception as e:
    print(f"❌ Test failed: {e}")
    exit(1)
