from pyngrok import ngrok
from app import app  # استورد تطبيق Flask من ملف app.py

# افتح نفق على البورت 5000
public_url = ngrok.connect(5000)
print("Access your app at:", public_url)

# شغل التطبيق
app.run()
