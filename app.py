# AI POSTER GENERATOR - MAIN APPLICATION
# File: app.py

import streamlit as st # type: ignore
import requests # type: ignore
import json
import sqlite3
from datetime import datetime
from PIL import Image
import io
import os
from pathlib import Path

# ============================================
# DATABASE SETUP
# ============================================

def init_database():
    """Initialize SQLite database for storing generation history"""
    conn = sqlite3.connect('poster_history.db')
    c = conn.cursor()
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS generations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            prompt TEXT NOT NULL,
            style TEXT,
            size TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            rating INTEGER DEFAULT 0,
            image_path TEXT
        )
    ''')
    
    conn.commit()
    conn.close()

def save_generation(prompt, style, size, image_path):
    """Save generation to database"""
    conn = sqlite3.connect('poster_history.db')
    c = conn.cursor()
    
    c.execute('''
        INSERT INTO generations (prompt, style, size, image_path)
        VALUES (?, ?, ?, ?)
    ''', (prompt, style, size, image_path))
    
    conn.commit()
    gen_id = c.lastrowid
    conn.close()
    return gen_id

def update_rating(gen_id, rating):
    """Update rating for a generation"""
    conn = sqlite3.connect('poster_history.db')
    c = conn.cursor()
    
    c.execute('UPDATE generations SET rating = ? WHERE id = ?', (rating, gen_id))
    
    conn.commit()
    conn.close()

def get_history(limit=10):
    """Get generation history"""
    conn = sqlite3.connect('poster_history.db')
    c = conn.cursor()
    
    c.execute('''
        SELECT id, prompt, style, size, timestamp, rating, image_path
        FROM generations
        ORDER BY timestamp DESC
        LIMIT ?
    ''', (limit,))
    
    results = c.fetchall()
    conn.close()
    return results

def get_best_prompts(limit=5):
    """Get prompts with highest ratings"""
    conn = sqlite3.connect('poster_history.db')
    c = conn.cursor()
    
    c.execute('''
        SELECT prompt, AVG(rating) as avg_rating, COUNT(*) as count
        FROM generations
        WHERE rating > 0
        GROUP BY prompt
        ORDER BY avg_rating DESC, count DESC
        LIMIT ?
    ''', (limit,))
    
    results = c.fetchall()
    conn.close()
    return results

# ============================================
# IMAGE GENERATION (HUGGING FACE API)
# ============================================

def generate_image_hf(prompt, api_key):
    """Generate image using Hugging Face API (FREE)"""
    
    # Using Stable Diffusion model from Hugging Face
    API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"
    
    headers = {"Authorization": f"Bearer {api_key}"}
    
    payload = {
        "inputs": prompt,
        "parameters": {
            "num_inference_steps": 30,
            "guidance_scale": 7.5
        }
    }
    
    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=120)
        
        if response.status_code == 200:
            image = Image.open(io.BytesIO(response.content))
            return image, None
        else:
            error_msg = f"Error: {response.status_code} - {response.text}"
            return None, error_msg
            
    except Exception as e:
        return None, str(e)

# ============================================
# PROMPT ENHANCEMENT
# ============================================

def enhance_prompt(base_prompt, style):
    """Enhance prompt based on style selection"""
    
    style_modifiers = {
        "Professional Poster": "professional poster design, clean layout, modern typography, high quality, detailed, 4k",
        "Social Media Post": "social media post, vibrant colors, eye-catching, instagram-worthy, trendy design",
        "Event Flyer": "event flyer design, promotional, attractive layout, bold text, attention-grabbing",
        "Minimalist": "minimalist design, clean, simple, elegant, white space, modern aesthetic",
        "Vintage": "vintage poster style, retro design, aged paper texture, classic typography",
        "Abstract Art": "abstract art, creative, artistic, unique composition, modern art style",
        "Corporate": "corporate design, professional, business style, clean and formal",
        "Colorful": "vibrant colors, colorful design, bright and energetic, eye-catching palette"
    }
    
    modifier = style_modifiers.get(style, "")
    enhanced = f"{base_prompt}, {modifier}" if modifier else base_prompt
    
    return enhanced

# ============================================
# STREAMLIT UI
# ============================================

def main():
    st.set_page_config(
        page_title="AI Poster Generator",
        page_icon="🎨",
        layout="wide"
    )
    
    # Initialize database
    init_database()
    
    # Create images directory
    Path("generated_images").mkdir(exist_ok=True)
    
    # Header
    st.title("🎨 AI Poster & Image Generator")
    st.markdown("Generate amazing posters and images using AI - **100% FREE!**")
    
    # Sidebar for settings
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # API Key input
        api_key = st.text_input(
            "Hugging Face API Key",
            type="password",
            help="Get your free API key from huggingface.co/settings/tokens"
        )
        
        if not api_key:
            st.warning("⚠️ Please enter your Hugging Face API key to start generating!")
            st.markdown("""
            **How to get FREE API Key:**
            1. Go to [huggingface.co](https://huggingface.co)
            2. Sign up (FREE)
            3. Go to Settings → Access Tokens
            4. Create new token (Read access)
            5. Copy and paste here
            """)
        
        st.divider()
        
        # Navigation
        page = st.radio("Navigation", ["🎨 Generate", "📜 History", "📊 Analytics"])
    
    # ============================================
    # GENERATE PAGE
    # ============================================
    
    if page == "🎨 Generate":
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("Create Your Poster")
            
            # Prompt input
            prompt = st.text_area(
                "Describe your poster/image:",
                placeholder="e.g., A futuristic city at sunset with flying cars",
                height=100
            )
            
            # Style selection
            style = st.selectbox(
                "Select Style:",
                [
                    "Professional Poster",
                    "Social Media Post",
                    "Event Flyer",
                    "Minimalist",
                    "Vintage",
                    "Abstract Art",
                    "Corporate",
                    "Colorful"
                ]
            )
            
            # Size selection
            size = st.selectbox(
                "Image Size:",
                ["1024x1024", "1024x768", "768x1024"]
            )
            
            # Get smart suggestions based on history
            best_prompts = get_best_prompts(3)
            if best_prompts:
                st.info("💡 **Successful prompts from history:**")
                for p, rating, count in best_prompts:
                    st.caption(f"⭐ {rating:.1f}/5 - \"{p[:50]}...\"")
            
            # Generate button
            generate_btn = st.button("🎨 Generate Image", type="primary", use_container_width=True)
            
            if generate_btn:
                if not api_key:
                    st.error("❌ Please enter your API key in the sidebar!")
                elif not prompt:
                    st.error("❌ Please enter a prompt!")
                else:
                    with st.spinner("🎨 Creating your masterpiece... This may take 30-60 seconds..."):
                        # Enhance prompt
                        enhanced_prompt = enhance_prompt(prompt, style)
                        
                        # Generate image
                        image, error = generate_image_hf(enhanced_prompt, api_key)
                        
                        if image:
                            # Save image
                            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                            image_path = f"generated_images/poster_{timestamp}.png"
                            image.save(image_path)
                            
                            # Save to database
                            gen_id = save_generation(prompt, style, size, image_path)
                            
                            # Store in session state
                            st.session_state['current_image'] = image
                            st.session_state['current_id'] = gen_id
                            st.session_state['current_path'] = image_path
                            
                            st.success("✅ Image generated successfully!")
                        else:
                            st.error(f"❌ Generation failed: {error}")
                            st.info("💡 **Tips:** Try simplifying your prompt or wait a minute and try again. Free API has rate limits.")
        
        with col2:
            st.subheader("Generated Image")
            
            # Display current image
            if 'current_image' in st.session_state:
                image = st.session_state['current_image']
                st.image(image, use_container_width=True)
                
                # Rating and download
                col_a, col_b, col_c = st.columns(3)
                
                with col_a:
                    if st.button("⭐ Rate 5/5", use_container_width=True):
                        update_rating(st.session_state['current_id'], 5)
                        st.success("Thanks for rating!")
                
                with col_b:
                    if st.button("👍 Rate 3/5", use_container_width=True):
                        update_rating(st.session_state['current_id'], 3)
                        st.success("Thanks for rating!")
                
                with col_c:
                    if st.button("👎 Rate 1/5", use_container_width=True):
                        update_rating(st.session_state['current_id'], 1)
                        st.success("Thanks for rating!")
                
                # Download button
                with open(st.session_state['current_path'], "rb") as file:
                    st.download_button(
                        label="📥 Download Image",
                        data=file,
                        file_name=f"ai_poster_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png",
                        mime="image/png",
                        use_container_width=True
                    )
            else:
                st.info("👈 Enter a prompt and click Generate to create your poster!")
                st.markdown("""
                **Example prompts:**
                - "A modern tech startup poster with blue and white colors"
                - "Vintage concert poster for a rock band"
                - "Minimalist yoga retreat flyer with peaceful colors"
                - "Colorful food festival advertisement"
                """)
    
    # ============================================
    # HISTORY PAGE
    # ============================================
    
    elif page == "📜 History":
        st.subheader("Generation History")
        
        history = get_history(20)
        
        if not history:
            st.info("No generations yet. Go to Generate page to create your first poster!")
        else:
            for gen in history:
                gen_id, prompt, style, size, timestamp, rating, image_path = gen
                
                with st.expander(f"🖼️ {prompt[:50]}... - {timestamp}"):
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        if os.path.exists(image_path):
                            st.image(image_path, use_container_width=True)
                        else:
                            st.warning("Image file not found")
                    
                    with col2:
                        st.write(f"**Prompt:** {prompt}")
                        st.write(f"**Style:** {style}")
                        st.write(f"**Size:** {size}")
                        st.write(f"**Rating:** {'⭐' * rating if rating > 0 else 'Not rated'}")
                        st.write(f"**Created:** {timestamp}")
                        
                        if os.path.exists(image_path):
                            with open(image_path, "rb") as file:
                                st.download_button(
                                    "📥 Download",
                                    data=file,
                                    file_name=f"poster_{gen_id}.png",
                                    mime="image/png"
                                )
    
    # ============================================
    # ANALYTICS PAGE
    # ============================================
    
    elif page == "📊 Analytics":
        st.subheader("Analytics & Insights")
        
        conn = sqlite3.connect('poster_history.db')
        c = conn.cursor()
        
        # Total generations
        c.execute('SELECT COUNT(*) FROM generations')
        total = c.fetchone()[0]
        
        # Average rating
        c.execute('SELECT AVG(rating) FROM generations WHERE rating > 0')
        avg_rating = c.fetchone()[0]
        
        # Most used style
        c.execute('''
            SELECT style, COUNT(*) as count
            FROM generations
            GROUP BY style
            ORDER BY count DESC
            LIMIT 1
        ''')
        top_style_result = c.fetchone()
        
        conn.close()
        
        # Display metrics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Generations", total)
        
        with col2:
            st.metric("Average Rating", f"{avg_rating:.1f}/5" if avg_rating else "N/A")
        
        with col3:
            if top_style_result:
                st.metric("Most Used Style", top_style_result[0])
        
        st.divider()
        
        # Best performing prompts
        st.subheader("🏆 Best Performing Prompts")
        best_prompts = get_best_prompts(10)
        
        if best_prompts:
            for i, (prompt, rating, count) in enumerate(best_prompts, 1):
                st.write(f"{i}. **{prompt}**")
                st.caption(f"⭐ Rating: {rating:.1f}/5 | Used {count} times")
        else:
            st.info("Start rating your generations to see best performing prompts!")
        
        st.divider()
        
        # Tips for better results
        st.subheader("💡 Tips for Better Results")
        st.markdown("""
        - **Be specific:** Instead of "a car", try "a red sports car at sunset"
        - **Add details:** Mention colors, mood, style, lighting
        - **Use style keywords:** "professional", "minimalist", "vibrant"
        - **Rate your images:** Help the system learn what works best
        - **Check history:** Reuse successful prompts and modify them
        """)

if __name__ == "__main__":
    main()