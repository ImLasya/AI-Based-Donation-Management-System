import os
import re
import logging
import yaml

logger = logging.getLogger(__name__)

CONFIG_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "config"))
CATEGORIES_FILE = os.path.join(CONFIG_DIR, "categories.yaml")

# Dynamic category map cache
DYNAMIC_CATEGORY_MAP = {}
DYNAMIC_DONATABLE_SET = set()

def load_categories_yaml():
    global DYNAMIC_CATEGORY_MAP, DYNAMIC_DONATABLE_SET
    if not os.path.exists(CATEGORIES_FILE):
        return

    try:
        with open(CATEGORIES_FILE, "r", encoding="utf-8") as f:
            categories = yaml.safe_load(f) or {}

        cat_map = {}
        donatable = set()
        for cat_name, items in categories.items():
            if items:
                for item in items:
                    clean_item = item.lower().strip()
                    cat_map[clean_item] = cat_name
                    if cat_name != "Other":
                        donatable.add(clean_item)

        DYNAMIC_CATEGORY_MAP = cat_map
        DYNAMIC_DONATABLE_SET = donatable
        logger.info(f"Loaded {len(cat_map)} item mappings from categories.yaml")
    except Exception as e:
        logger.error(f"Error loading categories.yaml: {e}")

# Initial load
load_categories_yaml()

# Centralized configuration fallback dictionaries/sets
DONATABLE_LABELS = {
    "book", "backpack", "handbag", "suitcase", "bottle", "cup", "bowl", 
    "spoon", "fork", "knife", "chair", "couch", "bed", "dining table", 
    "laptop", "keyboard", "mouse", "cell phone", "tv", "clock", "teddy bear", 
    "tie", "umbrella", "scissors", "toothbrush", "hair drier", "vase",
    "tshirt", "shirt", "pants", "jeans", "jacket", "sweater", "dress",
    "shoes", "slippers", "sandals", "socks", "cap", "bag", "blanket", "towel",
    "notebook", "pen", "pencil", "ruler", "school bag", "monitor", "phone",
    "charger", "headphones", "speaker", "tablet", "table", "sofa", "fan",
    "bucket", "utensils", "plate", "canned food", "biscuit packet", "toy car",
    "sports ball", "wheelchair", "walking stick", "crutches"
}

NON_DONATABLE_LABELS = {
    "person", "tree", "cloud", "sky", "road", "building", "grass", "animal", "plant",
    "bicycle", "car", "motorcycle", "airplane", "bus", "train", "truck", "boat",
    "traffic light", "fire hydrant", "stop sign", "parking meter", "bench",
    "bird", "cat", "dog", "horse", "sheep", "cow", "elephant", "bear", "zebra", "giraffe"
}

DONATION_CATEGORY_MAP = {
    "book": "Education", "notebook": "Education", "textbook": "Education", "pen": "Education", "pencil": "Education", "ruler": "Education",
    "tshirt": "Clothing", "t-shirt": "Clothing", "shirt": "Clothing", "pants": "Clothing", "jeans": "Clothing", "shorts": "Clothing",
    "jacket": "Clothing", "sweater": "Clothing", "hoodie": "Clothing", "dress": "Clothing", "skirt": "Clothing",
    "shoes": "Clothing", "slippers": "Clothing", "sandals": "Clothing", "socks": "Clothing", "cap": "Clothing",
    "bag": "Clothing", "backpack": "Clothing", "blanket": "Clothing", "towel": "Clothing",
    "laptop": "Electronics", "keyboard": "Electronics", "mouse": "Electronics", "monitor": "Electronics",
    "phone": "Electronics", "cell phone": "Electronics", "mobile phone": "Electronics", "smartphone": "Electronics", "charger": "Electronics", "headphones": "Electronics", "speaker": "Electronics", "tablet": "Electronics", "tv": "Electronics",
    "chair": "Household", "table": "Household", "sofa": "Household", "fan": "Household", "bucket": "Household",
    "bottle": "Household", "cup": "Household", "bowl": "Household", "spoon": "Household", "knife": "Household", "scissors": "Household", "scissor": "Household",
    "canned food": "Food", "biscuit packet": "Food",
    "teddy bear": "Toys", "toy car": "Toys", "sports ball": "Toys",
    "wheelchair": "Medical", "walking stick": "Medical", "crutches": "Medical"
}

POLISHED_LABELS = {
    "tv": "Television",
    "cell phone": "Mobile Phone",
    "mouse": "Computer Mouse",
    "remote": "Remote Control",
    "tshirt": "T-Shirt"
}

class DonationEligibilityService:
    @classmethod
    def get_display_label(cls, label: str) -> str:
        norm = cls.normalize_label(label)
        if norm in POLISHED_LABELS:
            return POLISHED_LABELS[norm]
        return label.replace("_", " ").replace("-", " ").title()

    @staticmethod
    def normalize_label(label: str) -> str:
        if not label:
            return ""
        val = label.lower().strip()
        val = re.sub(r'[-_]+', ' ', val)
        return val

    @classmethod
    def classify_detection(cls, label: str, category: str | None = None) -> str:
        norm = cls.normalize_label(label)

        # Check dynamic yaml set first
        if norm in DYNAMIC_DONATABLE_SET:
            return "DONATABLE"
        
        # Check explicit lists
        if norm in DONATABLE_LABELS:
            return "DONATABLE"
        if norm in NON_DONATABLE_LABELS:
            return "NON_DONATABLE"

        for bad in NON_DONATABLE_LABELS:
            if bad in norm:
                return "NON_DONATABLE"
                
        for good in DONATABLE_LABELS:
            if good in norm:
                return "DONATABLE"

        # Unknown object fallback: default to Other/Review Required
        logger.warning(f"[UNKNOWN_OBJECT] Detected object '{label}' not present in categories.yaml; defaulting to Other.")
        return "REVIEW_REQUIRED"

    @classmethod
    def is_donatable(cls, label: str) -> bool:
        norm = cls.normalize_label(label)
        if norm in DYNAMIC_DONATABLE_SET or norm in DONATABLE_LABELS:
            return True
        if norm in NON_DONATABLE_LABELS:
            return False
        return False

    @classmethod
    def get_donation_category(cls, label: str) -> str:
        norm = cls.normalize_label(label)
        if norm in DYNAMIC_CATEGORY_MAP:
            return DYNAMIC_CATEGORY_MAP[norm]
        return DONATION_CATEGORY_MAP.get(norm, "Other")

    @classmethod
    def get_rejection_reason(cls, label: str) -> str | None:
        status = cls.classify_detection(label)
        if status != "NON_DONATABLE":
            return None
            
        norm = cls.normalize_label(label)
        if norm == "person":
            return "ignored because it is a person"
        if norm in {"tree", "cloud", "sky", "road", "building", "grass", "plant"}:
            return "ignored because it is an environmental/background object"
        if norm in {"car", "bus", "truck", "motorcycle", "bicycle", "airplane", "boat"}:
            return "ignored because it is a vehicle"
        if norm in {"traffic light", "fire hydrant", "stop sign", "parking meter", "bench"}:
            return "ignored because it is public infrastructure"
        return f"ignored because '{label}' is not an eligible donation item"
