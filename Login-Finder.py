import requests
import tkinter as tk
from tkinter import messagebox, scrolledtext
import threading

def clean_url(raw_url):
    return raw_url.strip().strip("/").replace("http://", "").replace("https://", "")

def find_admin_pages():
    raw_input = url_entry.get().strip()
    if not raw_input:
        messagebox.showerror("خطا", "لطفاً آدرس سایت را وارد کنید.")
        return

    url = clean_url(raw_input)

    output_text.config(state='normal')
    result_field.config(state='normal')
    output_text.delete(1.0, tk.END)
    result_field.delete(1.0, tk.END)

    output_text.insert(tk.END, f" {url} :  در حال بررسی آدرس \n", "title")

    admin_paths = [
        "admin", "user", "login", "administrator", "admin1/", "admin2/", "admin3/", "admin4/", "admin5/",
        "usuarios/", "usuario/", "moderator/", "webadmin/", "adminarea/", "bb-admin/", "adminLogin/",
        "admin_area/", "panel-administracion/", "instadmin/", "memberadmin/", "administratorlogin/",
        "adm/", "admin/account.php", "admin/index.php", "admin/login.php", "admin/admin.php",
        "admin_area/admin.php", "admin_area/login.php", "siteadmin/login.php", "siteadmin/index.php",
        "siteadmin/login.html", "admin/account.html", "admin/index.html", "admin/login.html",
        "admin/admin.html", "admin_area/index.php", "bb-admin/index.php", "bb-admin/login.php",
        "bb-admin/admin.php", "admin/home.php", "admin_area/login.html", "admin_area/index.html",
        "admin/controlpanel.php", "admin.php", "admincp/index.asp", "admincp/login.asp",
        "admincp/index.html", "adminpanel.html", "webadmin.html", "webadmin/index.html",
        "webadmin/admin.html", "webadmin/login.html", "admin/admin_login.html", "admin_login.html",
        "panel-administracion/login.html", "admin/cp.php", "cp.php", "administrator/index.php",
        "administrator/login.php", "nsw/admin/login.php", "webadmin/login.php", "admin/admin_login.php",
        "admin_login.php", "administrator/account.php", "administrator.php", "admin_area/admin.html",
        "pages/admin/admin-login.php", "admin/admin-login.php", "admin-login.php", "bb-admin/index.html",
        "bb-admin/login.html", "acceso.php", "bb-admin/admin.html", "admin/home.html", "login.php",
        "modelsearch/login.php", "moderator.php", "moderator/login.php", "moderator/admin.php",
        "account.php", "pages/admin/admin-login.html", "admin/admin-login.html", "admin-login.html",
        "controlpanel.php", "admincontrol.php", "admin/adminLogin.html", "adminLogin.html", "home.html",
        "rcjakar/admin/login.php", "adminarea/index.html", "adminarea/admin.html", "webadmin.php",
        "webadmin/index.php", "webadmin/admin.php", "admin/controlpanel.html", "admin.html",
        "admin/cp.html", "cp.html", "adminpanel.php", "moderator.html", "administrator/index.html",
        "administrator/login.html", "user.html", "administrator/account.html", "administrator.html",
        "login.html", "modelsearch/login.html", "moderator/login.html", "adminarea/login.html",
        "panel-administracion/index.html", "panel-administracion/admin.html", "modelsearch/index.html",
        "modelsearch/admin.html", "admincontrol/login.html", "adm/index.html", "adm.html",
        "moderator/admin.html", "user.php", "account.html", "controlpanel.html", "admincontrol.html",
        "panel-administracion/login.php", "wp-login.php", "adminLogin.php", "admin/adminLogin.php",
        "home.php", "adminarea/index.php", "adminarea/admin.php", "adminarea/login.php",
        "panel-administracion/index.php", "panel-administracion/admin.php", "modelsearch/index.php",
        "modelsearch/admin.php", "admincontrol/login.php", "adm/admloginuser.php", "admloginuser.php"
    ]

    for word in admin_paths:
        path = word.strip()
        full_url = f"http://{url}/{path}"
        display_url = f"{url}/{path}"
        try:
            response = requests.get(full_url, timeout=5)
            if response.status_code == 200:
                output_text.insert(tk.END, f"\n [✅] پیدا شد  : {display_url}\n   ", "found")
                result_field.insert(tk.END, f"{display_url}\n", "found")
            else:
                output_text.insert(tk.END, f"\n [❌] پیدا نشد  :  {display_url}\n ", "notfound")
        except requests.RequestException:
            output_text.insert(tk.END, f"\n [⚠️] خطا در بررسی  : {display_url}\n", "error")

    output_text.config(state='disabled')
    result_field.config(state='normal')

# رابط گرافیکی
root = tk.Tk()
root.title("Arya Omidi جستجوی پنل ادمین سایت 🔍 - ساخته شده توسط ")
root.geometry("620x660")
root.configure(bg="#1e1e1e")
root.resizable(False, False)

font_vazir = ("Vazirmatn", 11, "bold")

tk.Label(root, text="( http یا https:// بدون ) : آدرس دامنه را وارد کنید 🔗", font=font_vazir, fg="white", bg="#1e1e1e").pack(pady=10)
url_entry = tk.Entry(root, width=50, font=font_vazir, bg="#2e2e2e", fg="white", insertbackground="white")
url_entry.pack(pady=5)

start_button = tk.Button(root, text="🚀 شروع جستجو", font=font_vazir, bg="#4CAF50", fg="white",
                         command=lambda: threading.Thread(target=find_admin_pages).start())
start_button.pack(pady=10)

tk.Label(root, text="  📋 وضعیت بررسی", font=font_vazir, fg="white", bg="#1e1e1e").pack()
output_text = scrolledtext.ScrolledText(root, width=70, height=10, font=font_vazir, bg="#2e2e2e", fg="white")
output_text.pack(pady=5)
output_text.tag_config("found", foreground="#00FF00")
output_text.tag_config("notfound", foreground="#FFD700")
output_text.tag_config("error", foreground="#FF4444")
output_text.tag_config("title", foreground="#00BFFF")
output_text.config(state='disabled')

tk.Label(root, text=" ✅ لینک‌های پیدا شده", font=font_vazir, fg="white", bg="#1e1e1e").pack()
result_field = scrolledtext.ScrolledText(root, width=70, height=8, font=font_vazir, bg="#2e2e2e", fg="white")
result_field.pack(pady=5)
result_field.tag_config("found", foreground="#00FF00")

tk.Label(root, text="Arya Omidi :  طراحی و توسعه", font=("Vazirmatn", 10), fg="#888", bg="#1e1e1e").pack(pady=5)
tk.Label(root, text=" lordarya1  :   گیت‌هاب", font=("Vazirmatn", 10), fg="#888", bg="#1e1e1e").pack(pady=5)
tk.Label(root, text=" @Lordaryam   :   تلگرام", font=("Vazirmatn", 10), fg="#888", bg="#1e1e1e").pack(pady=5)
import os
import sys

def resource_path(relative_path):
    """پیدا کردن مسیر فایل در حالت exe"""
    try:
        base_path = sys._MEIPASS  # مسیر موقت در حالت exe
    except Exception:
        base_path = os.path.abspath(".")  # مسیر معمولی در حالت توسعه
    return os.path.join(base_path, relative_path)

# استفاده از آیکون
root.iconbitmap(resource_path("iconapp.ico"))


root.mainloop()
