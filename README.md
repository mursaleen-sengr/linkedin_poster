# 🚀 LinkedIn Post Generator

A comprehensive LinkedIn post generator using OpenRouter LLMs that creates full-fledged, technical posts with retry logic and Streamlit frontend.

## ✨ Features

- **Modern UI/UX**: Clean, professional interface with custom styling
- **Comprehensive Posts**: Generate 1500-3000+ character technical posts
- **Technical Focus**: Strong engineering hooks and detailed implementation stories
- **Persona Management**: Upload or select existing personas (JSON format)
- **Writing Style Control**: Upload or select writing styles (Markdown format)  
- **Multi-Model Support**: 29 free OpenRouter models with automatic retry
- **Real-time Analytics**: Post metrics including character count, word count, and read time
- **Status Indicators**: Visual feedback for configuration readiness

## 🎯 Post Characteristics

**Creates comprehensive technical posts featuring:**
- Strong technical hooks (Redis discoveries, debugging victories, architecture insights)
- Detailed implementation context with real metrics
- Multiple technical insights and learnings
- Specific tools, frameworks, and performance numbers
- Architecture patterns and debugging processes
- Engaging questions for community interaction

**Perfect for:** Technical recruiting, engineering brand building, sharing real project learnings

## 🚀 Quick Start

### Option 1: Automatic Setup
```bash
./start.sh
```

### Option 2: Manual Setup

1. **Get OpenRouter API Key**:
   - Visit [OpenRouter.ai](https://openrouter.ai)
   - Create account and get your free API key

2. **Configure Environment**:
   ```bash
   cp .env.example .env
   # Edit .env and add: OPENROUTER_API_KEY=your_key_here
   ```

3. **Test Setup**:
   ```bash
   uv run python test.py
   ```

4. **Start App**:
   ```bash
   uv run streamlit run main.py
   ```

5. **Open Browser**: http://localhost:8501

## 📁 Project Structure

```
poster/
├── main.py              # Streamlit frontend app
├── generator.py         # LinkedIn post generator with OpenRouter
├── test.py              # Test suite for validation
├── start.sh             # Quick startup script
├── .env.example         # Environment template
├── personas/            # JSON persona files
│   └── technical_persona.json
├── wiritng_styles/      # Markdown writing style files  
│   └── technical_ws.md
└── prompts/             # System prompt templates
    └── system_prompt.txt
```

## 🎯 How to Use

### Step 1: Configure Settings (Sidebar)
- **Persona**: Select "Technical Persona" or upload your own JSON
- **Writing Style**: Select "Technical Ws" or upload your own markdown
- **Model**: Choose specific model or use "Auto (try all)" for retry logic

### Step 2: Generate Post
- Enter your content/topic in the text area
- Click "🚀 Generate LinkedIn Post"
- Copy the generated post to LinkedIn!

### Example Input:
```
Today I learned about Redis caching in FastAPI applications. 
The performance improvement was incredible - 90% faster response times!
```

### Example Output:
```
THE REDIS BREAKTHROUGH.

FastAPI + Redis = 90% faster response times.

What I learned:
→ Caching isn't just optimization. It's transformation.
↳ The difference between 2 seconds and 200ms changes everything.
⤍ Start with your slowest queries first.

Progress over perfection.
```

## 🤖 Available Models (29 Free Models)

The app includes automatic retry across 29 free OpenRouter models:

- **Top Tier**: Gemini 2.0 Flash, Llama 3.3 70B, Hermes 3 405B
- **Coding Focused**: Qwen 3 Coder, KAT-Coder Pro  
- **Fast Models**: Gemma 3 series, Nemotron Nano
- **Specialized**: DeepResearch, LongCat Flash, Trinity Mini

If one model fails, it automatically tries the next one.

## 📝 File Formats

### Persona JSON Example:
```json
{
  "name": "Your Name",
  "role": "Your Role",
  "expertise_domains": ["Domain 1", "Domain 2"],
  "content_principles": ["Principle 1", "Principle 2"],
  "target_audience": {
    "primary": ["Engineers", "Recruiters"]
  }
}
```

### Writing Style Markdown:
- Hook systems (CAPS, Contrarian, Micro-stories)
- Bullet formatting (→ ↳ ⤍ ◼)
- Templates (Tech Learning, Build-in-Public)
- Character limits and formatting rules

## 🛠️ Development

### Dependencies (managed by uv):
- `streamlit` - Web frontend
- `requests` - OpenRouter API calls  
- `python-dotenv` - Environment variables

### Testing:
```bash
uv run python test.py
```

### Adding Models:
Edit the `MODELS` list in `generator.py` with new OpenRouter model IDs.

## 🚨 Troubleshooting

**Import Errors**: Run with `uv run` to use the correct environment
```bash
uv run streamlit run main.py  # ✅ Correct
streamlit run main.py         # ❌ May fail
```

**API Errors**: Check your `.env` file has correct API key
```bash
# .env file content:
OPENROUTER_API_KEY=sk-or-v1-xxxxx
```

**No Models Working**: Check OpenRouter status and API key validity

## 💡 Tips

- **Character Limit**: LinkedIn posts should be 900-1,200 characters
- **Hook Importance**: First 2 lines determine if people read more  
- **Bullet Usage**: Use → for main points, ↳ for sub-points
- **Model Selection**: "Auto" mode tries all models if one fails
- **Content Types**: Works for summaries, learnings, updates, reflections

---

*Built with ❤️ using Streamlit and OpenRouter. Clean code, no complexity.*