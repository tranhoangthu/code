# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("dashboard")  
        else:
            return render(request, "login.html", {"error": "Sai tài khoản hoặc mật khẩu"})
    return render(request, "login.html")

def dashboard(request):
    return render(request, "dashboard.html")
tk.Label(self.frame, text=f"Chào mừng, {username}!", font=("Arial", 16, "bold"), bg="#ffffff", fg="#4caf50").pack(pady=10)
tk.Label(self.frame, text="Đây là dashboard quản lý học sinh.", font=("Arial", 12), bg="#ffffff").pack(pady=5)
tk.Button(self.frame, text="Đăng xuất", bg="#f44336", fg="white", relief="flat", command=self.logout).pack(pady=20)