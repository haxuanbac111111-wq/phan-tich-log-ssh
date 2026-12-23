import paramiko
import time

IP_MAY_CHU = "127.0.0.1"
DANH_SACH_USER = ["root", "admin", "test", "user1"]

print(f"Bắt đầu gửi 20 yêu cầu đăng nhập SSH sai mật khẩu tới {IP_MAY_CHU}...")

for i in range(1, 21):
    user_thu = DANH_SACH_USER[i % len(DANH_SACH_USER)]
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        ssh.connect(IP_MAY_CHU, port=22, username=user_thu, password=f"sai_mat_khau_{i}", timeout=3)
    except Exception:
        print(f"Lần {i:02d}: Thử tài khoản '{user_thu}' -> Thất bại (Đã ghi vào auth.log)")
    finally:
        ssh.close()
    time.sleep(0.6)

print("Hoàn tất quá trình tạo dữ liệu log thử nghiệm!")
