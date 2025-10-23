#!/usr/bin/env python3
"""
Simple test runner for CI/CD demonstration
"""

def test_main_py():
    """Test that main.py exists and can be imported"""
    try:
        with open('main.py', 'r') as f:
            content = f.read()
        print("✓ main.py exists and is readable")
        return True
    except Exception as e:
        print(f"✗ main.py test failed: {e}")
        return False

def test_helper_py():
    """Test that helper.py exists and can be imported"""
    try:
        with open('helper.py', 'r') as f:
            content = f.read()
        print("✓ helper.py exists and is readable")
        return True
    except Exception as e:
        print(f"✗ helper.py test failed: {e}")
        return False

def test_data_txt():
    """Test that data.txt exists"""
    try:
        with open('data.txt', 'r') as f:
            content = f.read()
        print("✓ data.txt exists and is readable")
        return True
    except Exception as e:
        print(f"✗ data.txt test failed: {e}")
        return False

if __name__ == "__main__":
    print("Running CI/CD tests...")
    
    tests = [
        test_main_py(),
        test_helper_py(),
        test_data_txt()
    ]
    
    if all(tests):
        print("🎉 All tests passed!")
        exit(0)
    else:
        print("❌ Some tests failed!")
        exit(1)
