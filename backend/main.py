from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import SessionLocal
from routes import auth_routes, detection_routes, donation_routes
import models
import yolo_model

def run_seeder():
    from database import engine
    try:
        models.Base.metadata.create_all(bind=engine)
        print("Database tables created/verified successfully.")
    except Exception as e:
        print(f"Database table creation in seeder warning: {e}")

    db = SessionLocal()
    try:
        import auth
        
        # Seed Donor
        donor_email = "aarav@example.com"
        try:
            if not db.query(models.User).filter(models.User.email == donor_email).first():
                user = models.User(
                    email=donor_email,
                    password_hash=auth.hash_password("Donor@2026"),
                    role=models.UserRole.DONOR,
                    is_active=True
                )
                db.add(user)
                db.flush()
                profile = models.DonorProfile(
                    user_id=user.id,
                    full_name="Aarav Sharma",
                    phone="+91 98765 43210",
                    city="Bengaluru",
                    state="Karnataka"
                )
                db.add(profile)
                db.commit()
                print("Seeded donor mock user: aarav@example.com")
        except Exception as e:
            db.rollback()
            print(f"Failed to seed donor: {e}")

        # Seed NGO
        try:
            ngo_email = "priya@hopefoundation.org"
            if not db.query(models.User).filter(models.User.email == ngo_email).first():
                tenant = models.Tenant(
                    name="Hope Foundation",
                    tenant_type="NGO",
                    slug="hope-foundation",
                    is_active=True
                )
                db.add(tenant)
                db.flush()

                user = models.User(
                    email=ngo_email,
                    password_hash=auth.hash_password("Ngo@2026"),
                    role=models.UserRole.NGO,
                    is_active=True
                )
                db.add(user)
                db.flush()
                profile = models.NGOProfile(
                    tenant_id=tenant.id,
                    user_id=user.id,
                    organization_name="Hope Foundation",
                    registration_number="KA/2015/0012345",
                    contact_person="Priya Nair",
                    phone="+91 80 4000 1234",
                    address="12 Residency Road, Bengaluru 560025",
                    city="Bengaluru",
                    state="Karnataka",
                    mission="Empowering children through education."
                )
                db.add(profile)
                db.flush()
                for area in ["Education", "Food"]:
                    fa = models.NGOFocusArea(ngo_id=profile.id, focus_area=area)
                    db.add(fa)
                db.commit()
                print("Seeded NGO mock user: priya@hopefoundation.org")
        except Exception as e:
            db.rollback()
            print(f"Failed to seed NGO: {e}")

        # Seed Admin
        try:
            admin_email = "admin@donateai.org"
            if not db.query(models.User).filter(models.User.email == admin_email).first():
                user = models.User(
                    email=admin_email,
                    password_hash=auth.hash_password("Admin@2026"),
                    role=models.UserRole.ADMIN,
                    is_active=True
                )
                db.add(user)
                db.commit()
                print("Seeded admin mock user: admin@donateai.org")
        except Exception as e:
            db.rollback()
            print(f"Failed to seed admin: {e}")

        # Seed default Demands for NGO Hope Foundation
        try:
            if not db.query(models.NGODemand).first():
                from datetime import date
                priya = db.query(models.User).filter(models.User.email == "priya@hopefoundation.org").first()
                if priya and priya.ngo_profile:
                    if not priya.ngo_profile.tenant_id:
                        tenant = models.Tenant(
                            name="Hope Foundation",
                            tenant_type="NGO",
                            slug="hope-foundation",
                            is_active=True
                        )
                        db.add(tenant)
                        db.flush()
                        priya.ngo_profile.tenant_id = tenant.id
                        db.commit()

                    demand = models.NGODemand(
                        tenant_id=priya.ngo_profile.tenant_id,
                        ngo_id=priya.id,
                        title="Urgent Textbooks and Clothing Need",
                        description="Looking for primary school mathematics textbooks and children's winter clothing.",
                        priority="HIGH",
                        status="OPEN",
                        city=priya.ngo_profile.city,
                        needed_by_date=date(2026, 8, 1)
                    )
                    db.add(demand)
                    db.flush()

                    item1 = models.NGODemandItem(
                        demand_id=demand.id,
                        item_name="Textbook",
                        category="Books",
                        quantity_needed=10,
                        minimum_condition="Good"
                    )
                    item2 = models.NGODemandItem(
                        demand_id=demand.id,
                        item_name="T-shirt",
                        category="Clothing",
                        quantity_needed=20,
                        minimum_condition="Fair"
                    )
                    db.add(item1)
                    db.add(item2)
                    db.commit()
                    print("Seeded default NGO demands for Hope Foundation")
        except Exception as e:
            db.rollback()
            print(f"Failed to seed demands: {e}")
    except Exception as e:
        print(f"Seeder run error: {e}")
    finally:
        db.close()

app = FastAPI(title="DonateAI Backend API")

try:
    from database import engine
    models.Base.metadata.create_all(bind=engine)
    print("Database tables created/verified on app initialization.")
except Exception as e:
    print(f"Initial table creation warning: {e}")

# Configure CORS origins (allowing standard dev server localhosts + production domains)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount routes routers
app.include_router(auth_routes.router)
app.include_router(detection_routes.router)
app.include_router(donation_routes.router)

def load_yolo_model():
    from config import settings
    import os
    import glob
    import logging
    logger = logging.getLogger("uvicorn.error")

    weights_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "weights"))
    model_to_load = None

    # Option 1: Use pretrained COCO model (yolo26s.pt) for 100% real-world webcam generalization
    if settings.YOLO_MODEL_PATH and os.path.exists(settings.YOLO_MODEL_PATH):
        logger.info(f"Loading explicitly configured YOLO model path: {settings.YOLO_MODEL_PATH}")
        model_to_load = settings.YOLO_MODEL_PATH
    else:
        # Default to yolo26s.pt base model for real-world generalization
        base_weights = os.path.join(weights_dir, "yolo26s.pt")
        if os.path.exists(base_weights):
            model_to_load = base_weights
            logger.info(f"Loading pretrained COCO model (Option 1): {model_to_load}")
        else:
            model_to_load = "yolo26s.pt"
            logger.info("Loading pretrained COCO model: yolo26s.pt")

    if not model_to_load:
        # Fallback chain: base models
        candidates = [settings.YOLO_BASE_MODEL, settings.YOLO_MODEL_NAME, "yolo26s.pt", "yolo11s.pt", "yolov8s.pt"]
        unique_candidates = []
        for c in candidates:
            if c and c not in unique_candidates:
                unique_candidates.append(c)

        for candidate in unique_candidates:
            if os.path.exists(candidate) or not candidate.endswith(".pt"):
                model_to_load = candidate
                logger.info(f"Fallback to base model candidate: {model_to_load}")
                break

    if not model_to_load:
        err_msg = "No trained donation detector model or base weights found. Run train_yolo.py to train."
        logger.error(err_msg)
        yolo_model.yolo_error = err_msg
        yolo_model.yolo_instance = None
        return

    try:
        from ultralytics import YOLO
        yolo_model.yolo_instance = YOLO(model_to_load)
        logger.info(f"YOLO model loaded successfully: {model_to_load}")
    except Exception as e:
        yolo_model.yolo_error = str(e)
        yolo_model.yolo_instance = None
        logger.error(f"Failed to load YOLO model ({model_to_load}): {e}")

@app.on_event("startup")
def startup_event():
    try:
        from database import engine
        models.Base.metadata.create_all(bind=engine)
        print("Database tables created/verified successfully.")
    except Exception as e:
        print(f"Database table creation warning/error: {e}")

    run_seeder()
    load_yolo_model()

@app.get("/")
def read_root():
    return {"message": "Welcome to DonateAI API. Go to /docs for OpenAPI spec."}
