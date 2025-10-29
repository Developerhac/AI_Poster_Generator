# 🎨 AI Poster Generator - Setup Guide

## 100% FREE Image Generation with AI Learning Capabilities

---

## 📋 **Prerequisites**

✅ Python 3.13.7 (You have this!)
✅ Windows 10 (You have this!)
✅ Internet connection
✅ FREE Hugging Face account

---

## 🚀 **Step-by-Step Setup**

### **Step 1: Create Project Folder**

Open Command Prompt (Press `Win + R`, type `cmd`, press Enter) and run:

```bash
cd Desktop
mkdir AI_Poster_Generator
cd AI_Poster_Generator
```

### **Step 2: Save the Code**

1. Copy the entire Python code from the artifact above
2. Open Notepad or any text editor
3. Paste the code
4. Save as `app.py` in the `AI_Poster_Generator` folder

**Important:** Make sure it's saved as `.py` not `.txt`!

### **Step 3: Install Required Packages**

In the same Command Prompt window, run these commands one by one:

```bash
pip install streamlit
pip install requests
pip install pillow
pip install python-dotenv
```

Wait for each installation to complete. You should see "Successfully installed..." messages.

### **Step 4: Get FREE Hugging Face API Key**

1. Go to: https://huggingface.co/join
2. Sign up with your email (completely FREE)
3. Verify your email
4. Go to: https://huggingface.co/settings/tokens
5. Click "New token"
6. Give it a name: "poster_generator"
7. Select "Read" access
8. Click "Generate token"
9. **COPY THE TOKEN** - you'll need it!

### **Step 5: Run the Application**

In Command Prompt, run:

```bash
streamlit run app.py
```

**It will automatically open in your browser!** 🎉

If it doesn't open automatically, look for a URL like:
```
Local URL: http://localhost:8501
```
Copy and paste that into your browser.

---

## 🎯 **How to Use**

### **First Time:**

1. **Enter API Key**
   - In the sidebar (left), paste your Hugging Face API key
   - It will be saved for this session

2. **Generate Your First Poster**
   - Enter a description (e.g., "A futuristic city with neon lights")
   - Select a style (e.g., "Professional Poster")
   - Choose image size
   - Click "🎨 Generate Image"
   - Wait 30-60 seconds

3. **Rate Your Image**
   - Click ⭐ Rate 5/5 if you love it
   - Click 👍 Rate 3/5 if it's okay
   - Click 👎 Rate 1/5 if you don't like it

4. **Download Your Image**
   - Click "📥 Download Image" button
   - Image will be saved to your Downloads folder

### **Ongoing Use:**

- **View History:** Click "📜 History" in sidebar to see all your generations
- **Check Analytics:** Click "📊 Analytics" to see best-performing prompts
- **Learn & Improve:** The system remembers what works best!

---

## 💡 **Example Prompts**

### **For Professional Posters:**
```
A modern tech conference poster, blue and white colors, minimalist design
```

### **For Social Media:**
```
Vibrant summer sale advertisement, tropical colors, palm trees, beach vibes
```

### **For Events:**
```
Jazz music festival poster, vintage style, saxophone silhouette, warm colors
```

### **For Marketing:**
```
Product launch poster for a smartphone, sleek design, modern technology
```

---

## 🎓 **How the Learning Works**

1. **You rate images** (1-5 stars)
2. **System tracks** which prompts get high ratings
3. **Suggestions appear** showing successful prompts
4. **You improve** by seeing what works

The more you use it, the smarter it gets! 🧠

---

## 📁 **Project Structure**

```
AI_Poster_Generator/
│
├── app.py                    # Main application
├── poster_history.db         # Database (auto-created)
└── generated_images/         # Your images (auto-created)
    ├── poster_20240101_120000.png
    ├── poster_20240101_120100.png
    └── ...
```

---

## 🔧 **Troubleshooting**

### **Problem: "pip is not recognized"**
**Solution:**
```bash
python -m pip install streamlit
```

### **Problem: "API request failed"**
**Solutions:**
- Check your internet connection
- Verify API key is correct
- Wait 1 minute and try again (free API has rate limits)
- Simplify your prompt

### **Problem: "Image generation takes too long"**
**Solutions:**
- First generation may take 60+ seconds (model loads)
- Subsequent generations are faster (20-40 seconds)
- Free API is slower than paid - this is normal!

### **Problem: "Module not found"**
**Solution:**
```bash
pip install --upgrade streamlit requests pillow
```

### **Problem: "Port already in use"**
**Solution:**
```bash
streamlit run app.py --server.port 8502
```

---

## 🎨 **Features Included**

✅ Text-to-Image generation
✅ 8 different style presets
✅ Multiple image sizes
✅ Rating system (1-5 stars)
✅ Generation history
✅ Analytics dashboard
✅ Smart prompt suggestions
✅ Download images
✅ SQLite database (learns from you!)
✅ Beautiful Streamlit UI

---

## 🚀 **Next Steps (Future Enhancements)**

Want to add more features? Here's what we can do next:

1. **Upload reference images** for style transfer
2. **Batch generation** (multiple images at once)
3. **Text overlay** on posters
4. **Templates** for common poster types
5. **Image editing** tools
6. **Export to PDF**
7. **Share to social media**

---

## 📊 **API Limits (FREE Tier)**

Hugging Face Free Tier:
- ✅ 1,000 API calls per month
- ✅ Rate limit: ~1 request per minute
- ✅ No credit card required
- ✅ Unlimited with local model (advanced setup)

---

## 🆘 **Need Help?**

If you run into issues:

1. Check the error message in Command Prompt
2. Make sure all packages installed correctly
3. Verify your API key is valid
4. Check internet connection
5. Try a simpler prompt first

---

## 🎉 **You're Ready!**

Run this command and start creating:

```bash
streamlit run app.py
```

**Happy Creating!** 🎨✨

---

## 📝 **For Your Resume/Portfolio**

**Project Name:** AI-Powered Poster Generator with Adaptive Learning

**Technologies:** 
- Python 3.13
- Streamlit (Web Framework)
- Hugging Face API (Stable Diffusion)
- SQLite (Database)
- PIL/Pillow (Image Processing)
- Machine Learning (Prompt Optimization)

**Features:**
- Text-to-image generation using state-of-the-art AI
- User feedback system with rating mechanism
- Adaptive learning from user preferences
- Full-stack web application
- Database-driven history and analytics
- Real-time image generation and processing

**Demonstrates:** 
Full-stack development, API integration, database design, ML concepts, user experience design, data persistence

---

**Questions? Issues? Want to add features?** Just ask! 🚀