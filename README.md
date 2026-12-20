Field Intelligence – Sales & Outlet Management Platform

A lightweight field operations platform designed for an Apple iPhone distribution business operating across Tamil Nadu.

Live Application:  https://fde-field-intelligence.streamlit.app/  
GitHub Repository: https://github.com/svegithub/fde-field-intelligence

---

1. Problem Statement

The business manages a network of retail outlets through 12 Business Development Managers (BDMs). Although historical billing and visit records are available, there is limited visibility into outlet performance and the quality of field interactions.

Field Intelligence brings outlet information, billing history and visit activity into one place. It also provides a structured workflow for BDMs to record outlet discussions and agreed follow-up actions.

The application is designed with the field representative as the primary user, while providing management with a consolidated view of business activity.

2. Key Features

Business Overview
- Consolidated outlet and BDM metrics.
- Total billing value and units billed.
- Monthly billing trend visualization.
- Outlet status distribution.
- BDM-wise historical visit activity.

Outlet Explorer
- Search outlets by name, outlet code or town.
- Filter outlets by town and outlet type.
- View outlet details, including owner, contact information and status.

Outlet Intelligence
- Select an individual outlet.
- View outlet profile and business details.
- Review historical billing performance.
- Explore monthly billing trends and units sold.
- View historical visit records.

Visit Management
- Select an outlet and assigned BDM.
- Record visit date and purpose.
- Display a checklist based on the outlet type.
- Capture discussion remarks and agreed next actions.
- Save visit records using SQLite.
- View recently recorded visit submissions.

The visit checklist is limited to five items per outlet type to keep the workflow practical for field representatives.

3. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Application framework | Streamlit |
| Data processing | Pandas |
| Data visualization | Plotly |
| Local database | SQLite |
| Data storage | CSV files |
| Version control | Git and GitHub |
| Deployment | Streamlit Community Cloud |

4. Project Structure

```text
fde-field-intelligence/
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   ├── bdms.csv
│   ├── billing-monthly.csv
│   ├── outlets.csv
│   └── visit-log.csv
│
├── database/
│   └── visits.db              # Created automatically
│
├── src/
│   ├── analytics.py
│   ├── data_loader.py
│   └── visit_manager.py
│
├── app.py
├── requirements.txt
├── README.md
├── AI-USAGE.md
└── .gitignore
```

5. Dataset Description

The application uses four supplied CSV datasets:

| Dataset | Purpose |
|---|---|
| `outlets.csv` | Outlet master information |
| `billing-monthly.csv` | Historical monthly billing records |
| `visit-log.csv` | Previously recorded field visits |
| `bdms.csv` | BDM information and territory assignments |

The supplied datasets are used as the historical business data source. The application prepares and processes these datasets before displaying them.

6. Local Setup and Execution

Prerequisites
- Python 3.10 or later
- Git
- VS Code or another Python editor

Step 1: Clone the repository

```bash
git clone https://github.com/svegithub/fde-field-intelligence.git
cd fde-field-intelligence
```

Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

Step 4: Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

7. Assumptions

- The supplied CSV files are treated as the initial source of truth.
- Outlet codes are used to associate outlet, billing and visit records.
- Historical billing and visit data are used for performance analysis.
- The BDM is selected manually when recording a new visit.
- Checklists are determined by outlet type and contain no more than five items.
- Visit remarks and agreed next actions are required before a new visit can be saved.
- Newly submitted visits are stored separately from the supplied historical visit log.

8. Limitations and What Was Left Out

This implementation focuses on providing a useful outlet intelligence and visit-recording workflow within the available development time.

The following capabilities are not included in this version:

- **GPS-based verification:** The application does not independently verify the BDM's physical presence at an outlet. A submitted visit is treated as a self-reported record.
- **Authentication and
