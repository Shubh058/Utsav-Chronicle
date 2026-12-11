# Utsav-Chronicle: The Living Indian Cultural & Culinary Almanac
## Software Requirements Specification (SRS)

**Course Code:** INT253  
**Course Name:** WEB DEVELOPMENT IN PYTHON USING DJANGO  
**Student Name:** Akshay Pratap Pandey  
**Student Registration Number:** 12310370  

**Prepared for:**  
Continuous Assessment 3  
Spring 2026  

---

## Table of Contents
- [Revision History](#revision-history)
- [1. Introduction](#1-introduction)
  - [1.1 Purpose](#11-purpose)
  - [1.2 Scope](#12-scope)
  - [1.3 Definitions, Acronyms, and Abbreviations](#13-definitions-acronyms-and-abbreviations)
  - [1.4 References](#14-references)
  - [1.5 Overview](#15-overview)
- [2. General Description](#2-general-description)
  - [2.1 Product Perspective](#21-product-perspective)
  - [2.2 Product Functions](#22-product-functions)
  - [2.3 User Characteristics](#23-user-characteristics)
  - [2.4 General Constraints](#24-general-constraints)
  - [2.5 Assumptions and Dependencies](#25-assumptions-and-dependencies)
- [3. Specific Requirements](#3-specific-requirements)
  - [3.1 External Interface Requirements](#31-external-interface-requirements)
    - [3.1.1 User Interfaces](#311-user-interfaces)
    - [3.1.2 Hardware Interfaces](#312-hardware-interfaces)
    - [3.1.3 Software Interfaces](#313-software-interfaces)
    - [3.1.4 Communications Interfaces](#314-communications-interfaces)
  - [3.2 Functional Requirements](#32-functional-requirements)
    - [3.2.1 Cultural Almanac Dashboard & Dynamic Multi-Faceted Filtering](#321-cultural-almanac-dashboard--dynamic-multi-faceted-filtering)
    - [3.2.2 Dual-Perspective "Lore vs. Logic" Ritual Decoupling Engine](#322-dual-perspective-lore-vs-logic-ritual-decoupling-engine)
    - [3.2.3 Linked Heirloom Kitchen & Interactive Serving Size Scaler](#323-linked-heirloom-kitchen--interactive-serving-size-scaler)
    - [3.2.4 "Parallel Traditions" Multi-State Solar/Harvest Comparator](#324-parallel-traditions-multi-state-solarharvest-comparator)
    - [3.2.5 Community Heritage Capsules & Asynchronous Diya (Upvote) Preservation](#325-community-heritage-capsules--asynchronous-diya-upvote-preservation)
    - [3.2.6 Quantitative Cultural Heritage Analytics & Visualizer](#326-quantitative-cultural-heritage-analytics--visualizer)
    - [3.2.7 Administrative Moderation & Batch Verification Management](#327-administrative-moderation--batch-verification-management)
  - [3.5 Non-Functional Requirements](#35-non-functional-requirements)
    - [3.5.1 Performance](#351-performance)
    - [3.5.2 Reliability](#352-reliability)
    - [3.5.3 Availability](#353-availability)
    - [3.5.4 Security](#354-security)
    - [3.5.5 Maintainability](#355-maintainability)
    - [3.5.6 Portability](#356-portability)
  - [3.7 Design Constraints](#37-design-constraints)
  - [3.9 Other Requirements](#39-other-requirements)
- [4. Analysis Models](#4-analysis-models)
  - [4.1 Data Flow Diagrams (DFD)](#41-data-flow-diagrams-dfd)
- [5. GitHub Link](#5-github-link)
- [6. Deployed Link](#6-deployed-link)
- [7. Client Approval Proof](#7-client-approval-proof)
- [8. Client Location Proof](#8-client-location-proof)
- [9. Transaction ID Proof](#9-transaction-id-proof)
- [10. Email Acknowledgement](#10-email-acknowledgement)
- [11. GST No.](#11-gst-no)
- [A. Appendices](#a-appendices)
  - [A.1 Appendix 1: Relational Data Schema & Entity Mapping](#a1-appendix-1-relational-data-schema--entity-mapping)
  - [A.2 Appendix 2: Vedic Shad-Ritu & Astronomical Almanac Reference](#a2-appendix-2-vedic-shad-ritu--astronomical-almanac-reference)

---

## Revision History

| Date | Version | Description | Author(s) |
| :--- | :--- | :--- | :--- |
| 15-Jan-2026 | 1.0.0 | Initial System Requirements Identification & Conceptual Model | Akshay Pratap Pandey |
| 02-Feb-2026 | 1.1.0 | Functional Specifications for Rituals & Kitchen Scaler Added | Akshay Pratap Pandey |
| 18-Feb-2026 | 1.2.0 | Non-Functional Requirements & REST-style JSON API Specs Added | Akshay Pratap Pandey |
| 21-Nov-2026 | 2.0.0 | Final Comprehensive SRS Document for CA3 Evaluation | Akshay Pratap Pandey |

---

## 1. Introduction

### 1.1 Purpose
The purpose of this Software Requirements Specification (SRS) document is to provide a complete, formal, and unambiguous description of the software requirements for **"Utsav-Chronicle: The Living Indian Cultural & Culinary Almanac."** This document establishes the functional and non-functional foundations required by software engineers, system architects, quality assurance evaluators, and academic reviewers to understand, audit, and extend the system. 

The primary intended audiences include:
1. **Academic Evaluators and Course Instructors**: To verify architectural rigor, database normalization, relational data modeling, and frontend-backend decoupling for Continuous Assessment.
2. **Software Developers and Maintainers**: To obtain exact specifications for models, views, business logic, asynchronous endpoints, and scaling mechanics.
3. **Cultural Humanities Researchers**: To understand how computational taxonomies map traditional ecological knowledge (TEK), Vedic seasonal divisions, and ancestral culinary science into a relational database.

### 1.2 Scope
- **Product Name**: Utsav-Chronicle: The Living Indian Cultural & Culinary Almanac
- **Product Type**: Full-Stack Web Application & Digital Anthropological Repository
- **What the Software Will Do**:
  - Catalog and contextualize hyper-local Indian festivals across the six Vedic Ritus (*Vasanta, Grishma, Varsha, Sharad, Hemanta, Shishira*) and geographical cultural zones (*North, South, East, West, North-East, Central*).
  - Decouple ceremonial ritual steps into an interactive **"Lore vs. Logic"** dual perspective, detailing both mythological symbolism and scientific/Ayurvedic/ecological rationales.
  - Scale heirloom festival recipes dynamically from 1x to 10x serving portions with real-time browser-based ingredient recalculation and interactive preparation checklists.
  - Run a **Parallel Traditions Comparator** that analyzes how simultaneous festivals (such as the Winter Solstice Harvest across Pongal, Magh Bihu, Lohri, and Uttarayan) express shared astronomical shifts through localized ecological and culinary practices.
  - Provide a crowdsourced preservation pipeline (**Community Heritage Capsules**) where authenticated citizens submit family customs, moderated via administrative curation and appreciated through an AJAX-powered **Diya (Upvote)** counter.
  - Provide quantitative cultural heritage analytics using dynamic **Chart.js** visualizations.
- **What the Software Will Not Do**:
  - The application is not an e-commerce platform for commercial transaction of puja items or food deliveries.
  - The application does not issue astrologically binding horoscope calculations (*Janampatri*); its scope is strictly restricted to seasonal-solar-lunar agronomic timing.

### 1.3 Definitions, Acronyms, and Abbreviations
- **SRS**: Software Requirements Specification
- **ORM**: Object-Relational Mapping (Django ORM)
- **Ritu**: Vedic division of the annual solar-lunar cycle into six two-month seasons (*Shad-Ritu*).
- **Uttarayana**: The six-month northward transit of the sun beginning with the Winter Solstice (*Makara Sankranti*).
- **Dakshinayana**: The six-month southward transit of the sun starting from the Summer Solstice (*Karka Sankranti*).
- **DFD**: Data Flow Diagram
- **AJAX**: Asynchronous JavaScript and XML (Fetch API)
- **CSRF**: Cross-Site Request Forgery
- **Sattvic**: Pure, yogic dietary category prepared without onion, garlic, or excessive heating stimulants.
- **Diya**: A traditional Indian clay oil lamp, utilized here as an interactive gamified appreciation/upvote token.
- **Manpaanai**: Traditional unglazed terracotta cooking vessel utilized in Dravidian harvest cooking.

### 1.4 References
1. IEEE Std 830-1998, *IEEE Recommended Practice for Software Requirements Specifications*.
2. Django Documentation (v6.1 / Stable), *Models, Views, Forms, Signals, and Management Commands*, Django Software Foundation (2024-2025).
3. Charaka Samhita, *Sutrasthana Chapter 6: Tasya Ashiteeya Adhyaya (Seasonal Regimens - Ritucharya)*, Chaukhambha Orientalia.
4. Indian National Science Academy (INSA), *History of Science in India: Astronomy, Agriculture, and Metallurgy*, New Delhi.
5. Tailwind CSS Documentation, *Utility-First CSS Framework (v3.x)*.
6. Chart.js Documentation, *Open Source HTML5 Canvas Charting Framework (v4.x)*.

### 1.5 Overview
This SRS is partitioned into four major sections:
- **Section 2 (General Description)** provides high-level perspectives, user persona categorization, environmental constraints, and system assumptions.
- **Section 3 (Specific Requirements)** presents external interface protocols, exhaustively enumerated functional requirements (using inputs, processing, outputs, and error handling), and non-functional quality standards.
- **Section 4 (Analysis Models)** illustrates the software architecture via Data Flow Diagrams (Levels 0, 1, and 2).
- **Sections 5 to 11** furnish course links, deployment targets, and academic/client verification proofs.
- **Section A (Appendices)** details the relational database schema and seasonal agronomic reference mappings.

---

## 2. General Description

### 2.1 Product Perspective
Utsav-Chronicle is an independent, self-contained, full-stack web application designed to bridge the chasm between digital humanities and modern web software engineering. In contrast to generic encyclopedic websites, Utsav-Chronicle operates as a specialized knowledge engine where cultural traditions are relational entities directly connected to geographical coordinates, bio-meteorological seasons, nutritional chemistry, and community verification states.

```
       +-------------------------------------------------------+
       |                Web Client (Browser)                  |
       |  HTML5 + Tailwind CSS + Alpine.js + Chart.js Engine   |
       +---------------------------+---------------------------+
                                   | HTTP / HTTPS / Fetch API
       +---------------------------v---------------------------+
       |             Django Web Application Server            |
       |  - Middleware (CSRF, Auth, Sessions, Security)        |
       |  - Routing Engine (urls.py)                           |
       |  - Business Controllers & REST Views (views.py)       |
       |  - Model Signals & Custom Managers (models.py)        |
       +---------------------------+---------------------------+
                                   | Django ORM Engine
       +---------------------------v---------------------------+
       |             Relational Database (SQLite/PostgreSQL)   |
       |  - Zones, States, Festivals, Rituals, Recipes,        |
       |    Ingredients, Capsules, User Accounts               |
       +-------------------------------------------------------+
```

### 2.2 Product Functions
1. **Multi-Faceted Regional & Seasonal Filtering**: Cross-filtering festivals across zones, Ritus, and parallel harvest tags.
2. **Dual-Perspective Ritual Decoupling**: Dynamic toggling between symbolic mythological lore and empirical Ayurvedic/ecological logic.
3. **Interactive Recipe Portion Scaling**: Real-time arithmetic adjustment of ingredient base weights according to requested serving counts.
4. **Multi-State Cross-Festival Comparison**: Side-by-side matrix contrasting rituals, handloom textiles, folk arts, and foods across simultaneous regional harvest festivals.
5. **Community Tradition Crowdsourcing**: Secure submission of hyper-local folklore with image handling and admin moderation.
6. **Gamified Diya (Upvote) Preservation**: Instant, non-reloading appreciation counters for living oral records.
7. **Quantitative Data Visualization**: Chart.js analytical dashboards showing festival seasonality, geographical coverage, and culinary profiles.
8. **Curatorial Administration**: Granular Django Admin management with stacked/tabular inlines and batch verification actions.

### 2.3 User Characteristics
The system defines three distinct user personas:
1. **Public Explorer / Student (Unauthenticated)**:
   - *Technical Aptitude*: General web user; browses on desktop or mobile.
   - *Goals*: Search festivals, compare regional traditions, read ritual rationales, view scaled recipes, and inspect cultural charts.
2. **Community Cultural Contributor (Authenticated User)**:
   - *Technical Aptitude*: Intermediate user; familiar with submitting forms and uploading digital photos.
   - *Goals*: Document ancestral family customs, track the verification status of submissions, and light Diyas to appreciate peer submissions.
3. **Cultural Curator / Academic Administrator (Staff / Superuser)**:
   - *Technical Aptitude*: High administrative aptitude; familiar with the Django administration panel.
   - *Goals*: Review pending capsules, verify authenticity, manage seed data, curate seasonal spotlight features, and maintain database integrity.

### 2.4 General Constraints
1. **Zero-Build Frontend Architecture**: The frontend relies on CDN-hosted Tailwind CSS and Alpine.js, eliminating complex Node/npm build steps to guarantee immediate portability across any evaluation machine.
2. **Relational Database Integrity**: All entities must strictly enforce referential integrity using appropriate cascading, many-to-many relationships, and unique constraints.
3. **Synchronous and Asynchronous Hybrid Execution**: Standard page transitions render server-side HTML via Django templates for SEO and accessibility, while real-time actions (Diya upvotes, serving scalers) operate via asynchronous JavaScript.
4. **Cross-Platform Compatibility**: The system must run smoothly on standard Unix, macOS, and Windows environments on Python 3.10 through 3.14.

### 2.5 Assumptions and Dependencies
- **Runtime Environment**: Python 3.10+ with standard standard library modules.
- **Core Frameworks**: Django 5.x / 6.x and Pillow 10.x+ for graphical asset handling.
- **Client Requirements**: Modern web browser (Chrome 90+, Firefox 88+, Safari 14+, Edge 90+) with JavaScript enabled.
- **Network**: Internet access is required during initial page load to pull CDN assets (Tailwind, Chart.js, Google Fonts); core business logic and database transactions run fully offline/locally.

---

## 3. Specific Requirements

### 3.1 External Interface Requirements

#### 3.1.1 User Interfaces
- **Visual Aesthetic**: Warm, museum-grade editorial layout inspired by historical Indian manuscripts and textiles.
- **Palette**: Deep Indigo (`#1E1B4B`), Warm Saffron (`#D97706`), Terracotta (`#B45309`), Turmeric Gold (`#F59E0B`), and Soft Parchment Cream (`#FDFBF7`).
- **Typography**: Editorial serif headings (*Cinzel*, *Playfair Display*) paired with clean sans-serif body (*Plus Jakarta Sans*).
- **Responsive Layout**: Fluid CSS grid and flexbox configurations adapting seamlessly across mobile (375px+), tablet (768px+), and desktop (1024px–1920px).

#### 3.1.2 Hardware Interfaces
- The web server requires a minimum of 512 MB RAM and 500 MB free storage for database records and uploaded media.
- End-user client devices require standard display hardware capable of rendering 32-bit color and standard screen resolutions.

#### 3.1.3 Software Interfaces
- **Operating Systems**: macOS (Darwin), Linux (Ubuntu, Debian, CentOS), Windows 10/11.
- **Database Engine**: SQLite 3.35+ (default development) / PostgreSQL 14+ (production ready).
- **Graphic Processing**: Python Imaging Library (Pillow) for file validation and storage.

#### 3.1.4 Communications Interfaces
- **Protocols**: HTTP/1.1 and HTTP/2 over TCP/IP; HTTPS for encrypted production delivery.
- **Data Exchange Format**: Standard form-encoded data for submissions and `application/json` for REST filtering, analytics feeds, and asynchronous upvote exchanges.

---

### 3.2 Functional Requirements

#### 3.2.1 Cultural Almanac Dashboard & Dynamic Multi-Faceted Filtering
- **3.2.1.1 Introduction**: The homepage dashboard serves as the discovery hub, housing the "Festival of the Season" spotlight, quick statistical telemetry, and dynamic multi-dimensional filters.
- **3.2.1.2 Inputs**:
  - Search query string (`q` via GET request).
  - Cultural Zone slug (`zone`: *all, north, south, east, west, north-east, central*).
  - Vedic Season identifier (`ritu`: *all, VASANTA, GRISHMA, VARSHA, SHARAD, HEMANTA, SHISHIRA*).
  - Harvest Cluster identifier (`cluster`: *all, "Winter Solstice Harvest", etc.*).
- **3.2.1.3 Processing**:
  - The request passes to `heritage.views.home_view`.
  - The `FestivalManager` executes query optimization using `select_related` and `prefetch_related` across states and cultural zones.
  - Custom `FestivalQuerySet` methods apply filter combinations in SQL.
  - The spotlight query extracts the featured record or defaults to the peak seasonal festival.
- **3.2.1.4 Outputs**:
  - Rendered `home.html` containing matching festival cards, active filter tags, statistical totals, and recent community capsules.
- **3.2.1.5 Error Handling**:
  - If a filter yields zero results, the system presents an empty-state message with a single-click reset link.

#### 3.2.2 Dual-Perspective "Lore vs. Logic" Ritual Decoupling Engine
- **3.2.2.1 Introduction**: Displays the chronological procedural steps of a festival, allowing users to toggle between mythological sacred lore and empirical scientific/ecological rationales.
- **3.2.2.2 Inputs**:
  - Festival slug passed through URL path (`/festival/<slug>/`).
  - User toggle events on client-side controls (`data-global-perspective` or card-level buttons).
- **3.2.2.3 Processing**:
  - `festival_detail_view` queries the database for the matching `Festival` record along with associated `RitualStep` records ordered by `step_order`.
  - DOM event listeners in `static/js/main.js` manipulate class lists (`hidden`, active styles) on the Lore (`section-lore`) and Logic (`section-logic`) containers without round-trip HTTP overhead.
- **3.2.2.4 Outputs**:
  - Synchronized perspective view: Side-by-side grid, sacred lore only, or scientific logic only.
- **3.2.2.5 Error Handling**:
  - If an invalid festival slug is requested, the system returns a standard HTTP 404 Not Found response.

#### 3.2.3 Linked Heirloom Kitchen & Interactive Serving Size Scaler
- **3.2.3.1 Introduction**: Houses authentic ceremonial recipes with serving size recalculation and an interactive preparation checklist.
- **3.2.3.2 Inputs**:
  - Baseline `serving_base` stored in `HeirloomRecipe`.
  - Target serving number selected by user via multiplier buttons (`2x, 4x, 6x, 8x`) or stepper buttons (`+`, `−`).
  - Checkbox toggle events on individual ingredients.
- **3.2.3.3 Processing**:
  - JavaScript extracts baseline quantities (`data-base-qty`) from each ingredient element.
  - Multiplier factor = $\frac{\text{Target Serving}}{\text{Base Serving}}$.
  - The script recalculates each item: $\text{New Quantity} = \text{Base Quantity} \times \text{Factor}$, formats the value to one decimal place, and triggers CSS pulse animations.
- **3.2.3.4 Outputs**:
  - Instantly updated DOM ingredient quantities and interactive checklist with crossed-out text upon preparation.
- **3.2.3.5 Error Handling**:
  - Minimum portion is clamped to 1; maximum portion is clamped to 24 to prevent overflow errors.

#### 3.2.4 "Parallel Traditions" Multi-State Solar/Harvest Comparator
- **3.2.4.1 Introduction**: Visual side-by-side comparison engine grouping parallel celebrations across India.
- **3.2.4.2 Inputs**:
  - Selected harvest cluster parameter (`cluster`, e.g., "Winter Solstice Harvest").
  - Optional custom comma-separated festival IDs (`ids`, e.g., `1,2,3,4`).
- **3.2.4.3 Processing**:
  - `compare_view` filters festivals matching the cluster or specified IDs.
  - Queries fetch related states, ritual steps, and heirloom recipes.
  - Template renders an 8-row comparative matrix aligning all selected festivals along identical dimensions.
- **3.2.4.4 Outputs**:
  - Side-by-side comparative table with sticky header columns.
- **3.2.4.5 Error Handling**:
  - If a custom selection contains fewer than 2 festivals, client-side validation prompts the user to select at least 2 entries.

#### 3.2.5 Community Heritage Capsules & Asynchronous Diya (Upvote) Preservation
- **3.2.5.1 Introduction**: Enables authenticated community members to submit oral family lore, while allowing visitors to appreciate records using a non-reloading Diya counter.
- **3.2.5.2 Inputs**:
  - `CommunityCapsuleForm` fields: `title`, `festival`, `village_town_name`, `state`, `family_tradition_story`, and optional `photo`.
  - AJAX POST request to `/api/capsule/<id>/upvote/` with CSRF token header.
- **3.2.5.3 Processing**:
  - On submission: validates input, associates record with `request.user`, marks `is_verified=False`, logs notification via post-save signal, and saves.
  - On upvote: checks authentication; toggles user presence in `upvotes` ManyToManyField; computes new upvote count; returns JSON `{status: 'success', upvoted: bool, upvote_count: int}`.
- **3.2.5.4 Outputs**:
  - Updated visual Diya counter with pulse animation and contextual toast notifications.
- **3.2.5.5 Error Handling**:
  - Unauthenticated upvote attempts return HTTP 401 with a prompt redirecting to the login portal.

#### 3.2.6 Quantitative Cultural Heritage Analytics & Visualizer
- **3.2.6.1 Introduction**: Renders aggregate database statistics via four Chart.js graphs.
- **3.2.6.2 Inputs**:
  - HTTP GET request to `/insights/` or JSON fetch to `/api/analytics/`.
- **3.2.6.3 Processing**:
  - Aggregate queries calculate festival distribution across the 6 Ritus, state representation by cultural zone, dietary tags across recipes, and festival counts per harvest cluster.
  - Data structures are serialized to JSON strings and injected into HTML5 canvas contexts.
- **3.2.6.4 Outputs**:
  - Polar area, doughnut, vertical bar, and horizontal bar charts with customized color schemes.
- **3.2.6.5 Error Handling**:
  - Empty datasets render zero-baseline axes without breaking JavaScript execution.

#### 3.2.7 Administrative Moderation & Batch Verification Management
- **3.2.7.1 Introduction**: Empowers cultural curators to manage records, edit inlines, and batch-approve community submissions.
- **3.2.7.2 Inputs**:
  - Administrative selection of capsule records in the Django Admin portal.
  - Execution of the `"Approve & Verify Selected Community Capsules"` action.
- **3.2.7.3 Processing**:
  - Executes bulk SQL `.update(is_verified=True)` on the selected queryset.
- **3.2.7.4 Outputs**:
  - Administrative confirmation banner and instant promotion of capsules to the public verified gallery.
- **3.2.7.5 Error Handling**:
  - Unauthorized access attempts by non-staff users redirect to administrative login.

---

### 3.5 Non-Functional Requirements

#### 3.5.1 Performance
- Core dashboard and detail views shall deliver complete server response times within **< 200 ms** on standard local hosting.
- Dynamic serving scaler calculations and ritual perspective toggles shall execute within **< 16 ms** (60 FPS DOM updates).
- Asynchronous Diya upvote API responses shall resolve within **< 150 ms** under normal network conditions.

#### 3.5.2 Reliability
- The system shall preserve relational referential integrity without orphan records via enforced Foreign Key constraints and automated model slug validation signals.
- Media upload handlers shall gracefully fail back to generated SVG mandala patterns whenever image files are missing, corrupted, or omitted.

#### 3.5.3 Availability
- The application architecture shall support 99.9% uptime when deployed behind standard WSGI/ASGI application gateways (e.g., Gunicorn, uWSGI) paired with Nginx reverse proxies.

#### 3.5.4 Security
- Cross-Site Request Forgery (CSRF) tokens shall be validated on all state-altering POST requests.
- All database queries shall execute through Django ORM parameterized queries to eliminate SQL injection vulnerabilities.
- Passwords must be hashed using PBKDF2 with SHA-256 password hashing.
- User input inside templates shall be automatically HTML-escaped to prevent Cross-Site Scripting (XSS).

#### 3.5.5 Maintainability
- The codebase follows standard Django modular architecture, segregating models, views, forms, signals, and template tags.
- Custom management commands (`seed_heritage`) allow clean database reconstruction in under 5 seconds.

#### 3.5.6 Portability
- The system runs on any operating system supporting Python 3.10+ (macOS, Windows, Linux).
- The zero-build CDN-based frontend eliminates npm dependencies and build artifacts.

---

### 3.7 Design Constraints
1. **Framework Constraint**: Must be implemented within Django 5.x / 6.x utilizing standard Django ORM and template inheritance patterns.
2. **Frontend Build Constraint**: No Webpack, Vite, or npm build pipelines; assets must execute natively in the browser via CDN imports.
3. **Database Portability**: SQLite for development and zero-configuration demonstration; fully compatible with PostgreSQL via standard `settings.py` driver configuration.

---

### 3.9 Other Requirements
- **Cultural Accuracy & Respect**: All textual documentation regarding sacred rites, deity names, and Vedic astronomical timings must adhere to recognized classical literature and regional practices.

---

## 4. Analysis Models

### 4.1 Data Flow Diagrams (DFD)

#### 4.1.1 DFD Level 0 (Context Analysis Diagram)
The Level 0 Context Diagram depicts the system boundary, external entities (Public Visitor, Authenticated Contributor, Administrator), and high-level data flows into and out of Utsav-Chronicle.

```
                  +--------------------------------------------------+
                  |                 Public Visitor                   |
                  +-----+--------------------------------------+-----+
                        |                                      ^
                        | 1. Query Params (Zone, Ritu, Q)      | 2. Rendered Views,
                        |    Serving Scaler Multipliers        |    Scaled Recipes,
                        v                                      |    Comparator Matrix
                  +-----+--------------------------------------+-----+
                  |                                                  |
                  |     0.0 UTSAV-CHRONICLE LIVING ALMANAC SYSTEM    |
                  |                                                  |
                  +-----+--------------------------------------+-----+
                        ^                                      ^
                        | 3. Auth Credentials, Lore Submissions| 5. Curation Telemetry,
                        |    Diya (Upvote) Action              |    Audit Reports
                        v                                      v
                  +-----+--------------------+   +-------------+-----+
                  |   Community Contributor  |   |    Curator / Admin|
                  +--------------------------+   +-------------------+
```

#### 4.1.2 DFD Level 1 (Decomposition of Subsystems)
The Level 1 diagram decomposes the system into its primary computational subsystems:
- **Process 1.0**: Almanac Search & Filter Controller
- **Process 2.0**: Lore vs. Logic Decoupling & Display Engine
- **Process 3.0**: Kitchen Serving Size Scaling Processor
- **Process 4.0**: Parallel Multi-State Tradition Comparator
- **Process 5.0**: Community Capsule & Diya Upvote Handler
- **Process 6.0**: Cultural Analytics Aggregation Engine
- **Process 7.0**: Administrative Curation & Verification Engine

```
                             +-------------------+
                             |   Public Visitor  |
                             +----+---------+----+
                                  |         |
                  +---------------+         +---------------+
                  |                                         |
                  v                                         v
         +--------+-------+                        +--------+-------+
         |  1.0 Almanac   |                        |  2.0 Ritual    |
         | Filter Engine  |                        | Perspective    |
         +--------+-------+                        +--------+-------+
                  |                                         |
                  | Read Festivals                          | Read Steps
                  v                                         v
         +--------+-----------------------------------------+-------+
         |                                                          |
         |                   DATABASE DATA STORE                    |
         |  [Zones] [States] [Festivals] [RitualSteps]              |
         |  [HeirloomRecipes] [Ingredients] [Capsules] [Users]      |
         |                                                          |
         +--------+-----------------------------------+-------------+
                  ^                                   ^
                  |                                   |
                  v                                   v
         +--------+-------+                  +--------+-------+
         |  3.0 Kitchen   |                  |  5.0 Capsule & |
         | Serving Scaler |                  | Diya Upvoting  |
         +----------------+                  +--------+-------+
                                                      ^
                                                      |
                                             +--------+----------+
                                             | Contributor User  |
                                             +-------------------+
```

#### 4.1.3 DFD Level 2 (Subsystem Decomposition: Diya Upvote & Capsule Processing)
Illustrates data validation, authentication verification, and atomic database updates when a contributor submits a heritage capsule or toggles an appreciation Diya:

```
[User Action] ---> 5.1 Auth & CSRF Check ---> [Pass] ---> 5.2 Form Data / Action Router
                                                                  |
                         +----------------------------------------+-------------------------------+
                         |                                                                        |
                         v                                                                        v
              [Capsule Submission]                                                         [Diya Upvote]
                         |                                                                        |
                         v                                                                        v
          5.3 Photo Handling & Validation                                           5.4 Query User Upvote State
                         |                                                                        |
                         v                                                                        v
          5.5 Write Record (is_verified=False)                                      5.6 Toggle Upvote Entry
                         |                                                                        |
                         v                                                                        v
          5.7 Trigger Post-Save Notification Signal                                 5.7 Return JSON {count, upvoted}
                         |                                                                        |
                         v                                                                        v
                  [Database Store]                                                          [DOM Updated]
```

---

## 5. GitHub Link
[ENTER YOUR REPOSITORY URL HERE, e.g., https://github.com/your-username/utsav-chronicle]

---

## 6. DEPLOYED LINK
[ENTER YOUR LIVE DEPLOYED WEB APPLICATION URL HERE, e.g., https://utsav-chronicle.vercel.app or pythonanywhere.com]

---

## 7. CLIENT APPROVAL PROOF
[ATTACH OR PASTE SCREENSHOT / SIGNED DOCUMENT OF CLIENT OR COURSE SPONSOR APPROVAL HERE]  
*Note for Academic Capstone Projects: If this capstone is developed for an academic department or university course evaluation, attach the course instructor approval confirmation or capstone committee approval slip.*

---

## 8. CLIENT LOCATION PROOF
[ATTACH GEO-TAGGED PHOTO / GOOGLE MAPS PIN / LETTERHEAD ADDRESS PROOF OF CLIENT OR INSTITUTION]  
*Campus / Institution Location: [ENTER UNIVERSITY CAMPUS OR CLIENT ADDRESS HERE]*

---

## 9. TRANSACTION ID PROOF
[ATTACH TRANSACTION ID / RECEIPT PROOF FOR DOMAIN / CLOUD HOSTING / SPONSORSHIP STIPEND IF APPLICABLE]  
*Transaction Reference / Hosting Invoice: [ENTER TRANSACTION ID / N/A ACADEMIC PROJECT]*

---

## 10. EMAIL ACKNOWLEDGEMENT
[ATTACH SCREENSHOT OF OFFICIAL EMAIL CORRESPONDENCE ACKNOWLEDGING THE PROJECT RECEIPT / SUBMISSION]

---

## 11. GST No.
[ENTER REGISTERED GST NUMBER OF CLIENT / INSTITUTION IF APPLICABLE, OR SPECIFY "N/A - NON-COMMERCIAL ACADEMIC REPOSITORY"]

---

## A. Appendices

### A.1 Appendix 1: Relational Data Schema & Entity Mapping
The following table details the primary database entities managed by the Django ORM:

| Model Entity | Key Database Fields | Primary Relationships |
| :--- | :--- | :--- |
| **`CulturalZone`** | `name`, `slug`, `description`, `climate_profile`, `color_code`, `icon_name` | One-to-Many with `IndianState` |
| **`IndianState`** | `name`, `slug`, `capital`, `primary_languages`, `svg_map_identifier`, `traditional_art_form` | Many-to-One with `CulturalZone`, Many-to-Many with `Festival` |
| **`Festival`** | `name`, `slug`, `ritu`, `lunar_solar_timing`, `harvest_cluster_tag`, `summary`, `mythological_historical_origin`, `ecological_astronomical_significance`, `primary_attire`, `primary_art_form`, `featured` | Many-to-Many with `IndianState`, One-to-Many with `RitualStep`, `HeirloomRecipe`, `CommunityCapsule` |
| **`RitualStep`** | `step_order`, `ritual_title`, `time_of_day`, `description`, `symbolic_meaning`, `scientific_ayurvedic_rationale` | Many-to-One with `Festival` |
| **`HeirloomRecipe`**| `dish_name`, `slug`, `region`, `prep_time_minutes`, `cooking_time_minutes`, `dietary_tag`, `cultural_story`, `ayurvedic_seasonal_benefit`, `serving_base`, `cooking_vessel` | Many-to-One with `Festival`, One-to-Many with `RecipeIngredient` |
| **`RecipeIngredient`**| `ingredient_name`, `base_quantity`, `unit`, `traditional_note` | Many-to-One with `HeirloomRecipe` |
| **`CommunityCapsule`**| `title`, `village_town_name`, `family_tradition_story`, `photo`, `is_verified`, `created_at` | Many-to-One with `User`, `Festival` (optional), `IndianState`; Many-to-Many with `User` (upvotes) |

### A.2 Appendix 2: Vedic Shad-Ritu & Astronomical Almanac Reference

| Vedic Ritu (Season) | Gregorian Calendar Months | Astrological & Solar Markers | Key Cataloged Festivals |
| :--- | :--- | :--- | :--- |
| **Vasanta (Spring)** | Mid-March to Mid-May | Chaitra & Vaishakha; Spring Equinox | Vernal New Year celebrations |
| **Grishma (Summer)** | Mid-May to Mid-July | Jyeshtha & Ashadha; Pre-monsoon dry heat | Water harvesting & lake festivals |
| **Varsha (Monsoon)** | Mid-July to Mid-September | Shravana & Bhadrapada; Southwest Monsoon | **Nuakhai** (Odisha upland first-paddy harvest) |
| **Sharad (Autumn)** | Mid-September to Mid-November | Ashvina & Kartika; Post-monsoon retreat | **Onam** (Kerala homecoming & harvest) |
| **Hemanta (Pre-Winter)**| Mid-November to Mid-January | Margashirsha & Pausha; Early mountain frost | **Hornbill Festival** (Nagaland inter-tribal peace) |
| **Shishira (Winter)** | Mid-January to Mid-March | Magha & Phalguna; Winter Solstice & Uttarayana | **Pongal** (TN), **Magh Bihu** (Assam), **Lohri** (Punjab), **Uttarayan** (Gujarat), **Losar** (Ladakh) |
