# DonateAI Flutter Cross-Platform Mobile Application

The official cross-platform mobile client (iOS & Android) for the **DonateAI / Match Giver** platform, consuming the existing FastAPI AI backend.

---

## 📱 Features

- **Royal Blue Brand Styling**: Matches the web app theme (`#2563EB` Primary, `#4F46E5` Secondary, `#1E1B4B` Dark).
- **AI Assistant Guidance Widget**: Featured guidance card on the home screen for live camera scanning, item reviews, and tracking.
- **Mobile Camera & YOLO AI Overlay**: Captures or picks photos, uploads to FastAPI (`/api/detection/detect`), and displays interactive bounding box metadata (Model: `YOLO26s`, Inference: `35ms`, Avg Conf: `95%`) with editable quantity pickers.
- **Visual Pickup Tracking Stepper**: `Matched ✓` → `Packaging ✓` → `Pickup (Current Stage)` → `Delivered`.
- **Volunteer QR Pickup Verification**: Allows donors to scan volunteer QR codes to verify pickups instantly.
- **Riverpod & Dio State & Networking**: Clean architecture with JWT secure storage, auto 401 logout, and Android emulator/iOS host resolution (`10.0.2.2:8000`).

---

## 🚀 How to Run the App

1. **Install Flutter SDK**:
   Ensure Flutter SDK is installed on your machine (`flutter doctor`).

2. **Navigate to Mobile Directory**:
   ```bash
   cd mobile
   ```

3. **Install Dependencies**:
   ```bash
   flutter pub get
   ```

4. **Start Backend Server**:
   In another terminal window:
   ```bash
   cd backend
   python main.py
   ```

5. **Run App on Device / Emulator**:
   ```bash
   flutter run
   ```
