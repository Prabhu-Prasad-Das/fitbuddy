import os
from fastapi import APIRouter, Form, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import get_db, save_user, save_plan, get_user, get_original_plan, update_plan, get_all_users, get_all_plans
from app.gemini_generator import generate_workout_gemini
from app.gemini_flash_generator import generate_nutrition_tip_with_flash
from app.updated_plan import update_workout_plan

router = APIRouter()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_DIR = os.path.join(os.path.dirname(BASE_DIR), "templates")
templates = Jinja2Templates(directory=TEMPLATE_DIR)

@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@router.post("/generate-workout", response_class=HTMLResponse)
async def generate_workout(
    request: Request,
    username: str = Form(...),
    user_id: str = Form(...),
    age: int = Form(...),
    weight: int = Form(...),
    goal: str = Form(...),
    intensity: str = Form(...),
    db: Session = Depends(get_db)
):
    # Generate workout and nutrition tip
    workout_plan = generate_workout_gemini(goal, intensity, age, weight)
    nutrition_tip = generate_nutrition_tip_with_flash(goal)
    
    # Check if user exists, if not create new user
    existing_user = get_user(db, user_id)
    if not existing_user:
        user_data = {
            "user_id": user_id,
            "username": username,
            "age": age,
            "weight": weight,
            "goal": goal,
            "intensity": intensity
        }
        save_user(db, user_data)
    else:
        # Update existing user data
        existing_user.username = username
        existing_user.age = age
        existing_user.weight = weight
        existing_user.goal = goal
        existing_user.intensity = intensity
        db.commit()
    
    # Save or update plan
    existing_plan = get_original_plan(db, user_id)
    if not existing_plan:
        plan_data = {
            "user_id": user_id,
            "original_plan": workout_plan,
            "nutrition_tip": nutrition_tip
        }
        save_plan(db, plan_data)
    else:
        # Update existing plan
        existing_plan.original_plan = workout_plan
        existing_plan.nutrition_tip = nutrition_tip
        existing_plan.updated_plan = None  # Reset updated plan
        db.commit()
    
    return templates.TemplateResponse("result.html", {
        "request": request,
        "username": username,
        "user_id": user_id,
        "age": age,
        "weight": weight,
        "goal": goal,
        "intensity": intensity,
        "workout_plan": workout_plan,
        "nutrition_tip": nutrition_tip
    })

@router.post("/submit-feedback", response_class=HTMLResponse)
async def submit_feedback(
    request: Request,
    user_id: str = Form(...),
    feedback: str = Form(...),
    db: Session = Depends(get_db)
):
    # Get original plan
    plan = get_original_plan(db, user_id)
    user = get_user(db, user_id)
    
    if not plan or not user:
        return templates.TemplateResponse("error.html", {
            "request": request,
            "message": "User or plan not found"
        })
    
    # Update plan based on feedback
    updated = update_workout_plan(plan.original_plan, feedback)
    update_plan(db, user_id, updated)
    
    # Generate new nutrition tip
    new_tip = generate_nutrition_tip_with_flash(user.goal)
    
    return templates.TemplateResponse("result.html", {
        "request": request,
        "username": user.username,
        "user_id": user.user_id,
        "age": user.age,
        "weight": user.weight,
        "goal": user.goal,
        "intensity": user.intensity,
        "workout_plan": updated,
        "nutrition_tip": new_tip,
        "updated": True
    })

@router.get("/view-all-users", response_class=HTMLResponse)
async def view_all_users(request: Request, db: Session = Depends(get_db)):
    users = get_all_users(db)
    plans = get_all_plans(db)
    
    # Combine user and plan data
    user_data = []
    for user in users:
        plan = next((p for p in plans if p.user_id == user.user_id), None)
        user_data.append({
            "user": user,
            "plan": plan
        })
    
    return templates.TemplateResponse("all_users.html", {
        "request": request,
        "user_data": user_data
    })
