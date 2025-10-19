import qrcode

# 1. QR cho lớp
img1 = qrcode.make("https://yourname.github.io/lop.html")
img1.save("qr_lop.png")

# 2. QR cho Hân
img2 = qrcode.make("https://yourname.github.io/han.html")
img2.save("qr_han.png")

# 3. QR cho mẹ
img3 = qrcode.make("https://yourname.github.io/me.html")
img3.save("qr_me.png")

print("✅ Đã tạo 3 ảnh: qr_lop.png, qr_han.png, qr_me.png")
