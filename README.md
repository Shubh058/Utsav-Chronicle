# Utsav-Chronicle: The Living Indian Cultural & Culinary Almanac
**An Advanced Full-Stack Django Web Application & Capstone Research Repository**

> *Where sacred mythology meets Ayurvedic chemistry, solar-lunar astronomy, and ancestral agricultural logic.*

---

## 🌟 Executive Overview
**Utsav-Chronicle** is a comprehensive, museum-grade full-stack web application built with Python and Django. Designed as an advanced university capstone repository, it archives the rich cultural heritage, hyper-local festivals, decoded ritual logic, and ancestral culinary traditions of the Indian subcontinent across the **six Vedic Ritus (seasons)**.

### Key Highlights
- **Lore vs. Logic Dual-Perspective Engine**: Interactive dual-mode cards for every ritual step that switch or expand between sacred mythological lore and scientific/ecological/Ayurvedic rationale (e.g. thermal physics, pest fumigation, circadian phototherapy, and soil mineralization).
- **Linked Heirloom Kitchen & Serving Scaler**: Traditional festival dishes paired with an interactive JavaScript serving size multiplier (recalculating ingredient quantities dynamically from 1x to 10x with real-time feedback) and an interactive ingredient prep checklist.
- **"Parallel Traditions" Comparator**: A multi-column comparative analysis matrix grouping parallel celebrations across India (such as the 4-state Winter Solstice Harvest: *Pongal* in Tamil Nadu vs. *Magh Bihu* in Assam vs. *Lohri* in Punjab vs. *Uttarayan* in Gujarat).
- **Community Heritage Capsules & Gamification**: Authenticated community contributors can record oral family traditions, grandmother recipes, and unlisted village rituals, supported by an asynchronous AJAX **"Diya (Upvote)"** mechanism and administrative verification moderation.
- **Cultural Heritage Analytics**: Interactive visualizations powered by Chart.js displaying seasonal festival distributions across the 6 Vedic Ritus, regional cultural zone representations, dietary profiles (Sattvic, Vegetarian, Coastal, Tribal), and harvest clusters.
- **Zero-Build Elegant UI**: Warm editorial manuscript aesthetic inspired by ancient Indian texts and textiles using Tailwind CSS (via CDN), Alpine.js, and Google Fonts (*Cinzel* and *Playfair Display*).

---

## 🛠️ Tech Stack & Architecture
- **Backend**: Python 3.14, Django 6.1, SQLite (compatible with PostgreSQL), Django ORM (`ForeignKey`, `ManyToManyField`, custom querysets, managers, and pre/post-save signals).
- **Frontend**: HTML5, Tailwind CSS (via CDN), Alpine.js, Vanilla JavaScript, Chart.js.
- **Media & Static**: Proper `MEDIA_ROOT` and `STATIC_ROOT` configuration with graceful SVG mandala/gradient fallback cards when photos are omitted.
- **Data Seeding**: Custom management command (`python manage.py seed_heritage`) populating 8 deeply cataloged Indian festivals across all cultural zones, 25 decoded rituals, 8 heirloom recipes, 51 ingredients, and 32 verified community capsules.

---

## 🚀 Quickstart & Setup Guide

### 1. Prerequisites
Ensure Python 3.10+ and pip are installed on your system.

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Seed Comprehensive Cultural Heritage Data
Run the custom seed command to automatically populate the database:
```bash
python manage.py seed_heritage
```
This seeds:
- 6 Cultural Zones (North, South, East, West, North-East, Central)
- 12 Indian States with cultural metadata and ISO codes
- 8 Deeply Detailed Festivals across all zones
- 25 Lore vs Logic Ritual Steps
- 8 Heirloom Recipes with scaled ingredients and traditional notes
- 32 Verified Community Capsules with active Diya upvotes
- Administrative and contributor accounts

### 5. Launch the Development Server
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000/` in your browser.

---

## 🔑 Pre-Seeded Accounts for Testing

| Role | Username | Password | Notes |
| :--- | :--- | :--- | :--- |
| **Superuser / Admin** | `admin` | `admin123` | Full access to Django Admin & verification actions |
| **Cultural Contributor** | `ananya_iyer` | `almanac123` | Active contributor with submitted capsules |
| **Cultural Contributor** | `harpreet_singh`| `almanac123` | Active contributor with submitted capsules |
| **Cultural Contributor** | `tapan_baruah`  | `almanac123` | Active contributor with submitted capsules |

---

## 🗄️ Relational Database Schema

```
[CulturalZone]
  ├── [IndianState] (ForeignKey: zone)
  │     ├── [CommunityCapsule] (ForeignKey: state)
  │     └── [Festival] (ManyToManyField: states)
  │           ├── [RitualStep] (ForeignKey: festival)
  │           │     ├── symbolic_meaning (The Lore)
  │           │     └── scientific_ayurvedic_rationale (The Logic)
  │           ├── [HeirloomRecipe] (ForeignKey: festival)
  │           │     ├── dietary_tag (Sattvic, Vegetarian, Coastal, Tribal)
  │           │     ├── ayurvedic_seasonal_benefit
  │           │     └── [RecipeIngredient] (ForeignKey: recipe)
  │           │           ├── base_quantity (calibrated for base serving)
  │           │           └── traditional_note
  │           └── [CommunityCapsule] (ForeignKey: festival, optional)
  │                 ├── [User] (ForeignKey: author)
  │                 ├── is_verified (Admin controlled)
  │                 └── upvotes (ManyToManyField: User, Diya counts)
```

---

## 📍 Route Directory

| URL Route | View Handler | Description |
| :--- | :--- | :--- |
| `/` | `home_view` | Cultural Almanac Dashboard, spotlight festival, search & seasonal filters |
| `/festival/<slug>/` | `festival_detail_view` | Deep-Dive Festival Page, Lore vs. Logic Switcher, Heirloom Kitchen Scaler |
| `/compare/` | `compare_view` | "Parallel Traditions" Multi-State Comparator (e.g. Winter Solstice Harvest) |
| `/capsules/` | `capsules_list_view` | Community Heritage Capsules Gallery with verified badge filtering |
| `/capsules/submit/` | `capsule_submit_view` | Authenticated tradition submission via clean ModelForm |
| `/insights/` | `insights_view` | Cultural Heritage Analytics powered by Chart.js (Ritus, Zones, Diets) |
| `/regions/` | `regional_explorer_view` | Geocultural Explorer: Clickable Cultural Zones and Indian States |
| `/api/festivals/` | `api_festivals_search` | Real-time JSON API for dynamic festival search & filtering |
| `/api/capsule/<id>/upvote/` | `api_capsule_upvote` | Asynchronous POST endpoint for Diya upvoting |
| `/api/analytics/` | `api_analytics_data` | JSON dataset for analytical charts |
| `/signup/` | `register_view` | User contributor registration |
| `/login/` | `login_view` | Contributor and Curator login |
| `/logout/` | `logout_view` | Safe session termination |
| `/profile/` | `profile_view` | User profile showing contributed and upvoted traditions |
| `/admin/` | Django Admin | Admin panel with custom actions (Approve & Verify Capsules) |

---

## 📜 Cultural Methodology & The 6 Vedic Ritus
The Hindu seasonal cycle (Shad-Ritu) divides the year into two solstitial transits (**Uttarayana** and **Dakshinayana**), each comprising three distinct two-month seasons:
1. **Vasanta (Spring)**: Chaitra & Vaishakha (Mid-March to Mid-May)
2. **Grishma (Summer)**: Jyeshtha & Ashadha (Mid-May to Mid-July)
3. **Varsha (Monsoon)**: Shravana & Bhadrapada (Mid-July to Mid-September)
4. **Sharad (Autumn)**: Ashvina & Kartika (Mid-September to Mid-November)
5. **Hemanta (Pre-Winter)**: Margashirsha & Pausha (Mid-November to Mid-January)
6. **Shishira (Winter)**: Magha & Phalguna (Mid-January to Mid-March)

Each festival in Utsav-Chronicle is anchored to this calendar to illustrate how ancestral rites synchronise human biological circadian rhythms with environmental realities.
