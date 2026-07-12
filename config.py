from pathlib import Path


# Base folder

BASE_DIR = Path(__file__).resolve().parent


# Output folder

OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(
    exist_ok=True
)


# Database

DATABASE_DIR = BASE_DIR / "database"

DATABASE_DIR.mkdir(
    exist_ok=True
)


DATABASE_FILE = DATABASE_DIR / "jobs.db"



# Target job titles

JOB_TITLES = [

    "Key Account Manager",

    "Strategic Account Manager",

    "Account Manager",

    "Customer Success Manager",

    "Partner Operations",

    "Business Operations",

    "Operations Manager",

    "Program Manager",

    "Program Coordinator",

    "Implementation Manager",

    "Deployment Manager",

    "Vendor Manager",

    "Fleet Operations",

    "Mobility Operations",

    "Operations Associate",

    "Project Coordinator"

]



# Matching keywords

KEYWORDS = [

    "operations",

    "client management",

    "account management",

    "partner management",

    "customer success",

    "deployment",

    "implementation",

    "fleet",

    "mobility",

    "electric vehicle",

    "EV",

    "vendor management",

    "program management",

    "stakeholder management",

    "cross functional"

]