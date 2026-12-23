HƯỚNG DẪN CÀI ĐẶT VÀ CHẠY CHƯƠNG TRÌNH PHÂN TÍCH LOG SSH
1. Cài đặt môi trường:
   sudo apt update && sudo apt install -y openssh-server python3-paramiko
   sudo systemctl start ssh
2. Chạy kịch bản tạo dữ liệu kiểm thử (gửi 20 lượt đăng nhập sai SSH):
   python3 mo_phong_tan_cong.py
3. Chạy chương trình phân tích chính và xuất báo cáo CSV:
   sudo python3 phan_tich_log.py
