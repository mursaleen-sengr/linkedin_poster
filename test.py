#!/usr/bin/env python3
"""
Simple test script to verify the LinkedIn Post Generator works correctly.
"""

import os
import json
from generator import LinkedInPostGenerator

def test_persona_loading():
    """Test loading the technical persona."""
    print("🧪 Testing persona loading...")
    
    generator = LinkedInPostGenerator()
    try:
        persona = generator.load_persona("personas/technical_persona.json")
        print(f"✅ Persona loaded: {persona['name']}")
        return True
    except Exception as e:
        print(f"❌ Persona loading failed: {e}")
        return False

def test_writing_style_loading():
    """Test loading the writing style."""
    print("🧪 Testing writing style loading...")
    
    generator = LinkedInPostGenerator()
    try:
        style = generator.load_writing_style("wiritng_styles/technical_ws.md")
        print(f"✅ Writing style loaded ({len(style)} characters)")
        return True
    except Exception as e:
        print(f"❌ Writing style loading failed: {e}")
        return False

def test_model_list():
    """Test model list generation."""
    print("🧪 Testing model list...")
    
    generator = LinkedInPostGenerator()
    try:
        models = generator.get_available_models()
        print(f"✅ {len(models)} models available")
        return True
    except Exception as e:
        print(f"❌ Model list failed: {e}")
        return False

def test_system_prompt():
    """Test system prompt creation."""
    print("🧪 Testing system prompt generation...")
    
    generator = LinkedInPostGenerator()
    try:
        persona = generator.load_persona("personas/technical_persona.json")
        style = generator.load_writing_style("wiritng_styles/technical_ws.md")
        prompt = generator.create_system_prompt(persona, style)
        print(f"✅ System prompt created ({len(prompt)} characters)")
        return True
    except Exception as e:
        print(f"❌ System prompt failed: {e}")
        return False

def main():
    print("🚀 LinkedIn Post Generator - Test Suite\n")
    
    # Check if API key exists
    if not os.getenv('OPENROUTER_API_KEY'):
        print("⚠️  OPENROUTER_API_KEY not set - API calls will fail")
        print("💡 Create .env file with your OpenRouter API key\n")
    
    tests = [
        test_persona_loading,
        test_writing_style_loading, 
        test_model_list,
        test_system_prompt
    ]
    
    passed = 0
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test failed with exception: {e}")
        print()
    
    print(f"📊 Test Results: {passed}/{len(tests)} passed")
    
    if passed == len(tests):
        print("🎉 All core functionality working!")
        print("🚀 Run 'streamlit run main.py' to start the app")
    else:
        print("⚠️  Some tests failed - check the errors above")

if __name__ == "__main__":
    main()