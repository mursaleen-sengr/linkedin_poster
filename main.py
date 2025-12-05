import streamlit as st
import os
import json
from typing import Optional
from generator import LinkedInPostGenerator

# Page config
st.set_page_config(
    page_title="LinkedIn Post Generator",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better aesthetics
st.markdown("""
<style>
    /* Main container styling */
    .main {
        padding-top: 2rem;
    }
    
    /* Header styling */
    .header-container {
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .header-title {
        color: white;
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-align: center;
    }
    
    .header-subtitle {
        color: #e3f2fd;
        font-size: 1.1rem;
        text-align: center;
        margin-bottom: 0;
    }
    
    /* Card styling */
    .custom-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        border: 1px solid #e0e0e0;
        margin-bottom: 1rem;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #f8f9fa;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
        width: 100%;
    }
    
    .stButton > button:hover {
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
        transform: translateY(-2px);
    }
    
    /* Info boxes */
    .info-box {
        background: #f0f7ff;
        border-left: 4px solid #2196f3;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 0 8px 8px 0;
    }
    
    .success-box {
        background: #f1f8e9;
        border-left: 4px solid #4caf50;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 0 8px 8px 0;
    }
    
    .warning-box {
        background: #fff3e0;
        border-left: 4px solid #ff9800;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 0 8px 8px 0;
    }
    
    /* Metrics styling */
    .metric-container {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
        text-align: center;
    }
    
    /* Text areas */
    .stTextArea textarea {
        border-radius: 8px;
        border: 2px solid #e0e0e0;
        transition: border-color 0.3s ease;
    }
    
    .stTextArea textarea:focus {
        border-color: #2196f3;
        box-shadow: 0 0 0 2px rgba(33, 150, 243, 0.1);
    }
    
    /* Remove default streamlit styling */
    .css-1rs6os {
        padding-top: 1rem;
    }
    
    /* Section headers */
    .section-header {
        font-size: 1.3rem;
        font-weight: 600;
        color: #1e3c72;
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #e3f2fd;
    }
</style>
""", unsafe_allow_html=True)

def load_existing_personas():
    """Load existing persona files from personas folder."""
    personas_dir = "personas"
    if not os.path.exists(personas_dir):
        return {}
    
    personas = {}
    for file in os.listdir(personas_dir):
        if file.endswith('.json'):
            name = file.replace('.json', '').replace('_', ' ').title()
            personas[name] = os.path.join(personas_dir, file)
    return personas

def load_existing_writing_styles():
    """Load existing writing style files from wiritng_styles folder."""
    styles_dir = "wiritng_styles"
    if not os.path.exists(styles_dir):
        return {}
    
    styles = {}
    for file in os.listdir(styles_dir):
        if file.endswith('.md'):
            name = file.replace('.md', '').replace('_', ' ').title()
            styles[name] = os.path.join(styles_dir, file)
    return styles

def main():
    # Custom header
    st.markdown("""
    <div class="header-container">
        <div class="header-title">LinkedIn Post Generator</div>
        <div class="header-subtitle">Generate comprehensive, technical LinkedIn posts using AI with your persona and writing style</div>
    </div>
    """, unsafe_allow_html=True)
    
    # About section
    with st.expander("About Comprehensive Technical Posts"):
        st.markdown("""
        <div class="info-box">
        <strong>This generator creates full-fledged, technical LinkedIn posts (1500-3000+ characters) featuring:</strong><br><br>
        
        <strong>Strong technical hooks</strong> - Engineering-focused opening lines<br>
        <strong>Detailed technical context</strong> - Real implementation stories<br>
        <strong>Specific metrics & examples</strong> - Performance numbers, tools, frameworks<br>
        <strong>Multiple insights</strong> - Comprehensive learnings and takeaways<br>
        <strong>Implementation details</strong> - Architecture patterns, debugging processes<br>
        <strong>Engaging questions</strong> - Community interaction and knowledge sharing<br><br>
        
        Perfect for showcasing real engineering expertise and building your technical brand!
        </div>
        """, unsafe_allow_html=True)
    
    # Initialize session state
    if 'generator' not in st.session_state:
        st.session_state.generator = LinkedInPostGenerator()
        if not st.session_state.generator.api_key:
            st.markdown("""
            <div class="warning-box">
            <strong>OpenRouter API Key Required</strong><br>
            Please set your OPENROUTER_API_KEY in a .env file to enable post generation.
            </div>
            """, unsafe_allow_html=True)
            
            st.code("OPENROUTER_API_KEY=your_key_here", language="bash")
            st.stop()
    
    # Sidebar for configuration
    with st.sidebar:
        st.markdown('<div class="section-header">Configuration</div>', unsafe_allow_html=True)
        
        # Persona selection
        st.markdown("### Persona")
        existing_personas = load_existing_personas()
        
        persona_option = st.radio(
            "Choose persona source:",
            ["Select existing", "Upload new"],
            key="persona_option"
        )
        
        if persona_option == "Select existing":
            if existing_personas:
                selected_persona = st.selectbox(
                    "Select persona:",
                    list(existing_personas.keys()),
                    key="persona_select"
                )
                persona_path = existing_personas[selected_persona]
            else:
                st.warning("No existing personas found")
                persona_path = None
        else:
            uploaded_persona = st.file_uploader(
                "Upload persona JSON:",
                type=['json'],
                key="persona_upload"
            )
            if uploaded_persona:
                # Save uploaded file temporarily
                persona_path = f"temp_persona_{uploaded_persona.name}"
                with open(persona_path, 'wb') as f:
                    f.write(uploaded_persona.read())
            else:
                persona_path = None
        
        # Writing style selection
        st.markdown("### Writing Style")
        existing_styles = load_existing_writing_styles()
        
        style_option = st.radio(
            "Choose writing style source:",
            ["Select existing", "Upload new"],
            key="style_option"
        )
        
        if style_option == "Select existing":
            if existing_styles:
                selected_style = st.selectbox(
                    "Select writing style:",
                    list(existing_styles.keys()),
                    key="style_select"
                )
                style_path = existing_styles[selected_style]
            else:
                st.warning("No existing writing styles found")
                style_path = None
        else:
            uploaded_style = st.file_uploader(
                "Upload writing style MD:",
                type=['md'],
                key="style_upload"
            )
            if uploaded_style:
                # Save uploaded file temporarily
                style_path = f"temp_style_{uploaded_style.name}"
                with open(style_path, 'wb') as f:
                    f.write(uploaded_style.read())
            else:
                style_path = None
        
        # Model selection
        st.markdown("### Model Selection")
        available_models = st.session_state.generator.get_available_models()
        
        model_names = ["Auto (try all)"] + [model["name"] for model in available_models]
        model_ids = [None] + [model["id"] for model in available_models]
        
        selected_model_idx = st.selectbox(
            "Choose model:",
            range(len(model_names)),
            format_func=lambda x: model_names[x],
            key="model_select"
        )
        
        selected_model = model_ids[selected_model_idx]
    
    # Main content area
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.markdown('<div class="section-header">Input Content</div>', unsafe_allow_html=True)
        
        st.markdown("""
        <div class="custom-card">
        """, unsafe_allow_html=True)
        
        content_input = st.text_area(
            "Enter your content/topic for LinkedIn post generation:",
            height=250,
            placeholder="""Example comprehensive content:

Today I implemented Redis caching in my FastAPI application and discovered some fascinating performance characteristics. Initial implementation gave us 3x faster response times, but memory usage was growing unexpectedly. After diving deeper, I found our cache invalidation strategy was flawed - keeping stale data too long. 

I implemented a smarter TTL strategy with sliding window expiration, added cache hit rate monitoring with Prometheus, and optimized serialization using msgpack instead of JSON. 

The results: 5x performance improvement, 40% reduction in database load, 99.2% cache hit rate, and stable memory usage under 2GB even with 100k+ cached objects.

Key learnings: Redis isn't just fast storage - it's a data structure server that requires thoughtful architecture decisions...""",
            key="content_input",
            help="Provide detailed technical context, metrics, and specific challenges you faced."
        )
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Status indicators
        col_status1, col_status2, col_status3 = st.columns(3)
        
        with col_status1:
            if persona_path:
                st.markdown('<div class="success-box">Persona Ready</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="warning-box">Select Persona</div>', unsafe_allow_html=True)
        
        with col_status2:
            if style_path:
                st.markdown('<div class="success-box">Style Ready</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="warning-box">Select Style</div>', unsafe_allow_html=True)
        
        with col_status3:
            if content_input.strip():
                st.markdown('<div class="success-box">Content Ready</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="warning-box">Add Content</div>', unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        generate_button = st.button(
            "Generate LinkedIn Post",
            type="primary",
            disabled=not (persona_path and style_path and content_input.strip()),
            use_container_width=True
        )
    
    with col2:
        st.markdown('<div class="section-header">Generated Post</div>', unsafe_allow_html=True)
        
        if generate_button and persona_path and style_path and content_input.strip():
            with st.spinner("Generating your comprehensive LinkedIn post..."):
                try:
                    # Load persona and writing style
                    persona = st.session_state.generator.load_persona(persona_path)
                    writing_style = st.session_state.generator.load_writing_style(style_path)
                    
                    # Generate post
                    result = st.session_state.generator.generate_post(
                        content_input,
                        persona,
                        writing_style,
                        selected_model
                    )
                    
                    if result["success"]:
                        st.markdown(f"""
                        <div class="success-box">
                        <strong>Post Generated Successfully</strong><br>
                        Model used: {result['model_used'].split('/')[-1]}
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Display the post in a custom container
                        st.markdown("""
                        <div class="custom-card">
                        """, unsafe_allow_html=True)
                        
                        st.text_area(
                            "Your LinkedIn Post:",
                            value=result["post"],
                            height=400,
                            key="generated_post",
                            help="Copy this content to your LinkedIn post"
                        )
                        
                        st.markdown("</div>", unsafe_allow_html=True)
                        
                        # Post analytics
                        st.markdown("### Post Analytics")
                        
                        col_stats1, col_stats2, col_stats3 = st.columns(3)
                        
                        with col_stats1:
                            st.markdown(f"""
                            <div class="metric-container">
                                <h3>{result["character_count"]}</h3>
                                <p>Characters</p>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        with col_stats2:
                            word_count = len(result["post"].split())
                            st.markdown(f"""
                            <div class="metric-container">
                                <h3>{word_count}</h3>
                                <p>Words</p>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        with col_stats3:
                            read_time = max(1, word_count // 200)
                            st.markdown(f"""
                            <div class="metric-container">
                                <h3>{read_time} min</h3>
                                <p>Read Time</p>
                            </div>
                            """, unsafe_allow_html=True)
                        
                        # Quality indicators
                        if result["character_count"] < 1000:
                            st.markdown("""
                            <div class="info-box">
                            <strong>Suggestion:</strong> Post could be more comprehensive for maximum technical impact.
                            </div>
                            """, unsafe_allow_html=True)
                        elif result["character_count"] > 3000:
                            st.markdown("""
                            <div class="success-box">
                            <strong>Excellent:</strong> Comprehensive technical post with strong professional impact!
                            </div>
                            """, unsafe_allow_html=True)
                        else:
                            st.markdown("""
                            <div class="success-box">
                            <strong>Great:</strong> Good length for engaging technical content.
                            </div>
                            """, unsafe_allow_html=True)
                        
                        # Action buttons
                        col_btn1, col_btn2 = st.columns(2)
                        with col_btn1:
                            if st.button("Copy to Clipboard", use_container_width=True):
                                st.info("Select all text in the post area and use Ctrl+C to copy")
                        with col_btn2:
                            if st.button("Generate New Post", use_container_width=True):
                                st.rerun()
                    
                    else:
                        st.markdown(f"""
                        <div class="warning-box">
                        <strong>Generation Failed:</strong> {result['error']}<br>
                        Please check your API key or try again.
                        </div>
                        """, unsafe_allow_html=True)
                
                except Exception as e:
                    st.markdown(f"""
                    <div class="warning-box">
                    <strong>Error:</strong> {str(e)}
                    </div>
                    """, unsafe_allow_html=True)
        
        elif not (persona_path and style_path and content_input.strip()):
            st.markdown("""
            <div class="info-box">
            <strong>Ready to Generate</strong><br>
            Configure your persona, writing style, and content in the sidebar and input area to get started.
            </div>
            """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
