import gspread
from oauth2client.service_account import ServiceAccountCredentials

scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name("google-sheets-creds.json", scope)
client = gspread.authorize(creds)

sheet = client.open_by_key("1Tt873KC3uC8qTEHYvDo8n8xw8VPXK-d2_9dEtdX1uiA")
print("✅ Connected to:", sheet.title)
