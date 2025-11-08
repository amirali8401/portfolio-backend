from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime
import json
import os

# ===== FASTAPI APP =====
app = FastAPI(
    title="Portfolio API",
    description="Backend API for Amirali Habashi's Portfolio",
    version="1.0.0"
)

# CORS - اجازه دسترسی به فرانت‌اند
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # همه دامنه‌ها مجاز هستند
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== MODELS =====
class ContactMessage(BaseModel):
    name: str
    email: EmailStr
    subject: str
    message: str

class ContactMessageResponse(BaseModel):
    id: int
    name: str
    email: str
    subject: str
    message: str
    created_at: str

class ProjectResponse(BaseModel):
    id: int
    title: str
    description: str
    image: str
    tags: List[str]
    category: str
    demo_link: Optional[str] = None
    code_link: Optional[str] = None

# ===== ذخیره‌سازی با فایل JSON =====
MESSAGES_FILE = "messages.json"

def load_messages():
    """بارگذاری پیام‌ها از فایل"""
    if os.path.exists(MESSAGES_FILE):
        try:
            with open(MESSAGES_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []

def save_messages(messages):
    """ذخیره پیام‌ها در فایل"""
    with open(MESSAGES_FILE, 'w', encoding='utf-8') as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)

# ===== ENDPOINTS =====

@app.get("/")
def root():
    """صفحه اصلی API"""
    return {
        "message": "🚀 Welcome to Portfolio API",
        "author": "Amirali Habashi",
        "version": "1.0.0",
        "status": "✅ Running",
        "endpoints": {
            "docs": "http://127.0.0.1:8000/docs",
            "health": "http://127.0.0.1:8000/health",
            "contact": "http://127.0.0.1:8000/api/contact",
            "messages": "http://127.0.0.1:8000/api/messages",
            "projects": "http://127.0.0.1:8000/api/projects"
        }
    }

@app.get("/health")
def health_check():
    """بررسی وضعیت سرور"""
    return {
        "status": "✅ Healthy",
        "timestamp": datetime.now().isoformat(),
        "total_messages": len(load_messages())
    }

# ===== Contact Form =====
@app.post("/api/contact", response_model=ContactMessageResponse, status_code=201)
def create_contact_message(message: ContactMessage):
    """
    دریافت و ذخیره پیام از فرم تماس
    """
    try:
        # بارگذاری پیام‌های قبلی
        messages = load_messages()
        
        # ساخت ID جدید
        new_id = max([m.get('id', 0) for m in messages], default=0) + 1
        
        # ساخت پیام جدید
        new_message = {
            "id": new_id,
            "name": message.name,
            "email": message.email,
            "subject": message.subject,
            "message": message.message,
            "created_at": datetime.now().isoformat()
        }
        
        # اضافه کردن و ذخیره
        messages.append(new_message)
        save_messages(messages)
        
        print(f"\n✅ پیام جدید دریافت شد!")
        print(f"📧 از: {message.name} ({message.email})")
        print(f"📝 موضوع: {message.subject}")
        print(f"💬 پیام: {message.message[:50]}...")
        print("-" * 50)
        
        return new_message
        
    except Exception as e:
        print(f"❌ خطا: {str(e)}")
        raise HTTPException(status_code=500, detail=f"خطا در ذخیره پیام: {str(e)}")

# ===== دریافت همه پیام‌ها =====
@app.get("/api/messages", response_model=List[ContactMessageResponse])
def get_all_messages(skip: int = 0, limit: int = 100):
    """
    دریافت تمام پیام‌های تماس
    """
    messages = load_messages()
    return messages[skip:skip + limit]

# ===== دریافت پروژه‌ها =====
@app.get("/api/projects", response_model=List[ProjectResponse])
def get_projects(category: Optional[str] = None):
    """
    دریافت لیست پروژه‌ها
    """
    projects = [
        {
            "id": 1,
            "title": "Portfolio Website",
            "description": "A modern, responsive portfolio website with interactive 3D elements and smooth animations.",
            "image": "🌐",
            "tags": ["HTML", "CSS", "JavaScript", "Three.js"],
            "category": "web",
            "demo_link": "#",
            "code_link": "#"
        },
        {
            "id": 2,
            "title": "Image Processing Tool",
            "description": "Advanced image processing tool with filters, edge detection, and object recognition capabilities.",
            "image": "👁️",
            "tags": ["Python", "OpenCV", "NumPy"],
            "category": "ai",
            "demo_link": "#",
            "code_link": "#"
        },
        {
            "id": 3,
            "title": "Automation Scripts",
            "description": "Collection of Python automation scripts for file handling, data processing, and task scheduling.",
            "image": "🤖",
            "tags": ["Python", "Automation", "Scripting"],
            "category": "python",
            "demo_link": "#",
            "code_link": "#"
        },
        {
            "id": 4,
            "title": "Django Web Application",
            "description": "Full-stack web application with authentication, database management, and REST API.",
            "image": "🎯",
            "tags": ["Django", "Python", "MySQL", "REST API"],
            "category": "web",
            "demo_link": "#",
            "code_link": "#"
        },
        {
            "id": 5,
            "title": "Raspberry Pi IoT Project",
            "description": "IoT solution for home automation with sensor monitoring and real-time data visualization.",
            "image": "🔧",
            "tags": ["Python", "IoT", "Raspberry Pi"],
            "category": "python",
            "demo_link": "#",
            "code_link": "#"
        },
        {
            "id": 6,
            "title": "FastAPI Backend",
            "description": "High-performance REST API with async operations, authentication, and comprehensive documentation.",
            "image": "⚡",
            "tags": ["FastAPI", "Python", "API"],
            "category": "web",
            "demo_link": "#",
            "code_link": "#"
        }
    ]
    
    # فیلتر بر اساس دسته‌بندی
    if category and category != "all":
        projects = [p for p in projects if p["category"] == category]
    
    return projects

# ===== حذف پیام =====
@app.delete("/api/messages/{message_id}")
def delete_message(message_id: int):
    """حذف یک پیام"""
    messages = load_messages()
    original_count = len(messages)
    messages = [m for m in messages if m['id'] != message_id]
    
    if len(messages) == original_count:
        raise HTTPException(status_code=404, detail="پیام یافت نشد")
    
    save_messages(messages)
    print(f"🗑️ پیام با ID {message_id} حذف شد")
    return {"message": "پیام با موفقیت حذف شد", "id": message_id}

# ===== اجرای سرور =====
if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("🚀 Starting Portfolio API Server...")
    print("="*60)
    print("📍 Server URL: http://127.0.0.1:8000")
    print("📚 API Docs:   http://127.0.0.1:8000/docs")
    print("💚 Health:     http://127.0.0.1:8000/health")
    print("="*60 + "\n")
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)