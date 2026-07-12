from pathlib import Path
from datetime import datetime

import pandas as pd

from jinja2 import Environment, FileSystemLoader

# ---------------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]

DATA = ROOT / "data" / "processed"

REPORTS = ROOT / "reports"

TEMPLATES = ROOT / "templates"

REPORTS.mkdir(exist_ok=True)

# ---------------------------------------------------------

performance = pd.read_csv(

    DATA / "07_scheme_performance_clean.csv"

)

nav = pd.read_csv(

    DATA / "02_nav_history_clean.csv"

)

# ---------------------------------------------------------

today = datetime.today().strftime("%d %B %Y")

total_funds = len(performance)

avg_return = round(

    performance["return_3yr_pct"].mean(),

    2

)

avg_sharpe = round(

    performance["sharpe_ratio"].mean(),

    2

)

# ---------------------------------------------------------

top_funds = (

    performance

    .sort_values(

        "return_3yr_pct",

        ascending=False

    )

    [[

        "scheme_name",

        "fund_house",

        "return_3yr_pct",

        "sharpe_ratio"

    ]]

    .head(10)

)

top_table = top_funds.to_html(

    index=False,

    classes="table"

)

# ---------------------------------------------------------

env = Environment(

    loader=FileSystemLoader(TEMPLATES)

)

template = env.get_template(

    "weekly_report.html"

)
# ---------------------------------------------------------
# Render HTML
# ---------------------------------------------------------

html = template.render(

    date=today,

    total_funds=total_funds,

    avg_return=f"{avg_return:.2f}%",

    avg_sharpe=f"{avg_sharpe:.2f}",

    top_table=top_table

)

# ---------------------------------------------------------
# Save HTML Report
# ---------------------------------------------------------

output_file = REPORTS / "weekly_summary.html"

with open(

    output_file,

    "w",

    encoding="utf-8"

) as f:

    f.write(html)

print()

print("=" * 60)

print("Weekly HTML Report Generated")

print("=" * 60)

print()

print(output_file)

# ---------------------------------------------------------
# OPTIONAL EMAIL CONFIGURATION
# ---------------------------------------------------------

SEND_EMAIL = False

EMAIL_ADDRESS = "your_email@gmail.com"

EMAIL_PASSWORD = "your_app_password"

RECIPIENT = "recipient@gmail.com"

# ---------------------------------------------------------

if SEND_EMAIL:

    import smtplib

    from email.mime.multipart import MIMEMultipart

    from email.mime.text import MIMEText

    message = MIMEMultipart("alternative")

    message["Subject"] = "Bluestock Weekly Mutual Fund Report"

    message["From"] = EMAIL_ADDRESS

    message["To"] = RECIPIENT

    with open(

        output_file,

        "r",

        encoding="utf-8"

    ) as f:

        html_content = f.read()

    message.attach(

        MIMEText(

            html_content,

            "html"

        )

    )

    with smtplib.SMTP(

        "smtp.gmail.com",

        587

    ) as server:

        server.starttls()

        server.login(

            EMAIL_ADDRESS,

            EMAIL_PASSWORD

        )

        server.send_message(

            message

        )

    print()

    print("Email sent successfully.")