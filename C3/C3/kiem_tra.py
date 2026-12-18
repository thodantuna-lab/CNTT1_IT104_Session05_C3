"""Bài C3 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html và starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, DanhSachPhong
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiemCss(__file__, "C3")
k.bo_khung(tieu_de="Lớp vẽ cuối tuần Bút Chì Màu")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
k.lien_ket_trong_trang()
k.nhom("HTML và tệp CSS")
k.co_lop("fee", "Ba dòng học phí mang lớp fee", the="p", chua_chu="Học phí", so=3)
k.co_tep_css()
k.lien_ket_css()
k.khong_css_trong_trang()
k.kiem_tep_css()
k.nhom("Các quy tắc đề yêu cầu")
k.quy_tac_nhom(["h1", "h2", "h3"], {"font-family": DanhSachPhong("Tahoma", "sans-serif", can_co_san=False), "color": "#22577a"},
               "Một quy tắc nhóm h1, h2, h3: phông Tahoma, họ chung sans-serif; màu #22577a")
k.quy_tac("nav a", {"font-weight": "700", "color": "#22577a", "text-decoration": "none"},
          "Liên kết điều hướng (nav a): đậm 700, màu #22577a, không gạch chân")
k.quy_tac(".fee", {"font-weight": "700", "color": "#a33d1f"}, "Học phí (.fee): đậm 700, màu #a33d1f")
k.quy_tac("footer p", {"font-size": "14px", "color": "#555555"}, "Dòng liên hệ (footer p): 14px, màu #555555")
k.ket_luan()
