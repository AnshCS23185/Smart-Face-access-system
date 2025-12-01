import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name("google-sheets-creds.json", scope)
client = gspread.authorize(creds)

def get_task(name):
    gc = gspread.service_account(filename='google-sheets-creds.json')
    sheet = client.open_by_key("11m1TraXnhhk6g8aQ7rEUPiGVa7oe5SoDOCon9IMBmjo")

    data = sheet.sheet1.get_all_records()


    for row in data:
        if row['Full Name'].lower() == name.lower():
            return {
                "Email": row['Email Address'],
                "Phone Number": str(row['Phone number']),
                "Task": row['Task'],
                "Room": row['Room Number'],
                "Department": row['Department']
            }

    return None
def log_login(name, empid):
    now = datetime.now()  # ✅ Define this
    spreadsheet = client.open_by_key("1Tt873KC3uC8qTEHYvDo8n8xw8VPXK-d2_9dEtdX1uiA")
    sheet = spreadsheet.sheet1  # or .worksheet("Sheet1") if needed
    sheet.append_row([name, empid, now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S")])
