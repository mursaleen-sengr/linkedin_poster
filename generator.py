import json
import os
from typing import Optional, Dict, Any, List
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class LinkedInPostGenerator:
    """Clean and simple LinkedIn post generator using OpenRouter API with retry logic."""
    
    # Free OpenRouter models with retry order
    MODELS = [
        "google/gemini-2.0-flash-exp:free",
        "meta-llama/llama-3.3-70b-instruct:free", 
        "nousresearch/hermes-3-llama-3.1-405b:free",
        "qwen/qwen3-235b-a22b:free",
        "google/gemma-3-27b-it:free",
        "qwen/qwen3-coder:free",
        "kwaipilot/kat-coder-pro:free",
        "tngtech/tng-r1t-chimera:free",
        "tngtech/deepseek-r1t2-chimera:free",
        "tngtech/deepseek-r1t-chimera:free",
        "alibaba/tongyi-deepresearch-30b-a3b:free",
        "mistralai/mistral-small-3.1-24b-instruct:free",
        "meituan/longcat-flash-chat:free",
        "nvidia/nemotron-nano-12b-v2-vl:free",
        "nvidia/nemotron-nano-9b-v2:free",
        "openai/gpt-oss-20b:free",
        "z-ai/glm-4.5-air:free",
        "allenai/olmo-3-32b-think:free",
        "qwen/qwen3-4b:free",
        "google/gemma-3-12b-it:free",
        "google/gemma-3-4b-it:free",
        "amazon/nova-2-lite-v1:free",
        "arcee-ai/trinity-mini:free",
        "moonshotai/kimi-k2:free",
        "cognitivecomputations/dolphin-mistral-24b-venice-edition:free",
        "google/gemma-3n-e2b-it:free",
        "google/gemma-3n-e4b-it:free",
        "meta-llama/llama-3.2-3b-instruct:free",
        "mistralai/mistral-7b-instruct:free"
    ]
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('OPENROUTER_API_KEY')
        if not self.api_key:
            print("⚠️ Warning: OPENROUTER_API_KEY not found - API calls will fail")
        
        self.base_url = "https://openrouter.ai/api/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        } if self.api_key else {}
    
    def load_persona(self, persona_path: str) -> Dict[str, Any]:
        """Load persona from JSON file."""
        try:
            with open(persona_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            raise ValueError(f"Error loading persona: {str(e)}")
    
    def load_writing_style(self, style_path: str) -> str:
        """Load writing style from markdown file."""
        try:
            with open(style_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            raise ValueError(f"Error loading writing style: {str(e)}")
    
    def create_system_prompt(self, persona: Dict[str, Any], writing_style: str) -> str:
        """Create system prompt combining persona and writing style."""
        return f"""You are an AI system responsible for generating comprehensive, technical LinkedIn posts for Muhammad Mursaleen.

PERSONA DATA:
{json.dumps(persona, indent=2)}

WRITING STYLE FRAMEWORK:
{writing_style}

CRITICAL REQUIREMENTS for post generation:

1. **TECHNICAL HOOKS**: Always start with a technical, engineering-focused hook that captures attention:
   - Technical discoveries/realizations
   - Engineering challenges solved
   - System architecture insights
   - Performance breakthroughs
   - Infrastructure learnings
   - Code debugging stories

2. **COMPREHENSIVE LENGTH**: Generate full-fledged posts (1500-3000+ characters):
   - Detailed technical context
   - Multiple insights and learnings
   - Real engineering examples
   - Actionable takeaways
   - Rich narrative with depth

3. **TECHNICAL DEPTH**: Include specific technical details:
   - Mention specific technologies, frameworks, tools
   - Include metrics, performance numbers when relevant
   - Reference architecture patterns
   - Discuss real implementation challenges
   - Share debugging processes and solutions

4. **STRUCTURE**: Use this enhanced format:
   - Strong technical hook (1-2 lines)
   - Detailed context/story (3-4 sentences)
   - Technical insights with bullet points
   - Implementation details or code snippets if relevant
   - Broader lessons learned
   - Call to action or question for engagement

5. **TONE**: Maintain the "learn in public" philosophy but with deeper technical substance:
   - Honest about challenges faced
   - Specific about solutions found
   - Educational without being preachy
   - Show real engineering thought process

Generate a comprehensive, technical LinkedIn post that showcases real engineering depth and learning."""

    def generate_post(self, content: str, persona: Dict[str, Any], writing_style: str, selected_model: Optional[str] = None) -> Dict[str, Any]:
        """Generate LinkedIn post with retry logic across models."""
        
        if not self.api_key:
            return {
                "success": False,
                "error": "OPENROUTER_API_KEY not found in environment variables",
                "post": None,
                "model_used": None
            }
        
        system_prompt = self.create_system_prompt(persona, writing_style)
        
        # Use selected model or try all models in order
        models_to_try = [selected_model] if selected_model else self.MODELS
        
        for model in models_to_try:
            try:
                payload = {
                    "model": model,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": f"Generate a LinkedIn post based on this content: {content}"}
                    ],
                    "temperature": 0.7,
                    "max_tokens": 1000
                }
                
                response = requests.post(
                    self.base_url,
                    headers=self.headers,
                    json=payload,
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    post_content = result['choices'][0]['message']['content']
                    
                    return {
                        "success": True,
                        "post": post_content,
                        "model_used": model,
                        "character_count": len(post_content)
                    }
                
            except Exception as e:
                print(f"Model {model} failed: {str(e)}")
                continue
        
        return {
            "success": False,
            "error": "All models failed to generate post",
            "post": None,
            "model_used": None
        }

    def get_available_models(self) -> List[Dict[str, str]]:
        """Get list of available models for dropdown."""
        return [
            {"id": model, "name": model.split('/')[-1].replace(':free', '').replace('-', ' ').title()}
            for model in self.MODELS
        ]
