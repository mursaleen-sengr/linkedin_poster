#!/usr/bin/env python3
"""
Test the updated comprehensive post generation
"""

import os
from generator import LinkedInPostGenerator

def test_comprehensive_post():
    """Test generating a comprehensive technical post."""
    
    # Create generator
    generator = LinkedInPostGenerator()
    
    # Load persona and style
    persona = generator.load_persona("personas/technical_persona.json")
    writing_style = generator.load_writing_style("wiritng_styles/technical_ws.md")
    
    # Test content
    content = """Today I implemented Redis caching in my FastAPI application and discovered some interesting performance characteristics. The initial implementation gave us 3x faster response times, but I noticed memory usage was growing unexpectedly. After diving deeper, I found that our cache invalidation strategy was flawed - we were keeping stale data for too long. I implemented a smarter TTL strategy and added monitoring for cache hit rates. The final result was 5x performance improvement with stable memory usage."""
    
    # Generate system prompt (this is what would be sent to LLM)
    system_prompt = generator.create_system_prompt(persona, writing_style)
    
    print("🧪 Testing comprehensive post generation...")
    print(f"📝 System prompt length: {len(system_prompt)} characters")
    print(f"📝 Content length: {len(content)} characters")
    
    print("\n" + "="*80)
    print("SYSTEM PROMPT PREVIEW:")
    print("="*80)
    print(system_prompt[:1000] + "..." if len(system_prompt) > 1000 else system_prompt)
    print("="*80)
    
    # Note: We can't actually call the API without a key, but we can see the prompt
    print("\n✅ System ready for comprehensive technical post generation!")
    print("💡 The prompt now emphasizes:")
    print("   - Technical hooks")
    print("   - 1500-3000+ character posts")
    print("   - Detailed technical context")
    print("   - Implementation specifics")
    print("   - Real engineering examples")

if __name__ == "__main__":
    test_comprehensive_post()