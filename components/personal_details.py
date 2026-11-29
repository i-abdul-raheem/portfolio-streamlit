import os


def personal_details(col):
    md = col.markdown
    md(f"# {os.getenv('PERSONAL_NAME')}")
    md(f"Email address: {os.getenv('PERSONAL_EMAIL')} | Work Permit: {os.getenv('PERSONAL_WORK_PERMIT')}")
    md(f"GitHub: {os.getenv('PERSONAL_GITHUB')} | Address: {os.getenv('PERSONAL_ADDRESS')}")
