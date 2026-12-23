import re
import csv
from collections import Counter

FILE_LOG_DAU_VAO = "/var/log/auth.log"
FILE_BAO_CAO_CSV = "ket_qua_canh_bao.csv"
NGUONG_CANH_BAO = 5

def phan_tich_nhat_ky(duong_dan_log):
    # Regex hỗ trợ cả chuẩn thời gian ISO-8601 (2026-12-11T...) lẫn Syslog truyền thống,
    # bắt cả 'Failed password' và 'drop connection ... penalty: failed authentication'
    mau_regex = r"^(\S+).*?(?:Failed password for (?:invalid user )?(\S+) from (\d+\.\d+\.\d+\.\d+)|drop connection #\d+ from \[(\d+\.\d+\.\d+\.\d+)\].*failed authentication)"
    
    bo_dem_ip = Counter()
    tai_khoan_theo_ip = {}

    try:
        with open(duong_dan_log, "r", encoding="utf-8", errors="ignore") as file:
            for dong in file:
                ket_qua = re.search(mau_regex, dong)
                if ket_qua:
                    if ket_qua.group(3):
                        tai_khoan = ket_qua.group(2)
                        dia_chi_ip = ket_qua.group(3)
                    else:
                        tai_khoan = "unknown (bi chan nhanh)"
                        dia_chi_ip = ket_qua.group(4)

                    bo_dem_ip[dia_chi_ip] += 1
                    if tai_khoan != "unknown (bi chan nhanh)" or dia_chi_ip not in tai_khoan_theo_ip:
                        tai_khoan_theo_ip[dia_chi_ip] = tai_khoan

    except FileNotFoundError:
        print(f"[LỖI] Không tìm thấy tệp nhật ký tại: {duong_dan_log}")
        return
    except PermissionError:
        print(f"[LỖI] Không đủ quyền đọc tệp {duong_dan_log}. Vui lòng chạy bằng lệnh 'sudo'!")
        return

    print("=" * 72)
    print(f"KẾT QUẢ PHÂN TÍCH NHẬT KÝ XÁC THỰC SSH (NGƯỠNG: {NGUONG_CANH_BAO} LẦN)")
    print("=" * 72)

    with open(FILE_BAO_CAO_CSV, "w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Dia_Chi_IP", "So_Lan_Sai", "Tai_Khoan_Bi_Do", "Muc_Do_Canh_Bao"])

        if not bo_dem_ip:
            print("Hệ thống an toàn. Không phát hiện lượt đăng nhập SSH thất bại nào.")
            return

        for ip, so_lan in bo_dem_ip.most_common():
            user_muc_tieu = tai_khoan_theo_ip[ip]
            if so_lan >= NGUONG_CANH_BAO:
                trang_thai = "NGUY HIEM - Tan cong Brute-force"
                print(f"[CẢNH BÁO ĐỎ] IP: {ip:<15} | Sai: {so_lan:<3} lần | User: {user_muc_tieu:<10} -> {trang_thai}")
            else:
                trang_thai = "Theo doi"
                print(f"[THEO DÕI]    IP: {ip:<15} | Sai: {so_lan:<3} lần | User: {user_muc_tieu:<10} -> {trang_thai}")

            writer.writerow([ip, so_lan, user_muc_tieu, trang_thai])

    print("=" * 72)
    print(f"Đã xuất báo cáo chi tiết ra tệp: {FILE_BAO_CAO_CSV}")

if __name__ == "__main__":
    phan_tich_nhat_ky(FILE_LOG_DAU_VAO)
