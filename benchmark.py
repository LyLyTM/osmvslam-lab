"""6 bảng kiểm chứng từ số trong abstract arXiv:2612.46086."""
from fractions import Fraction as F

import osmvslam_lab as L


def pct(x):
    return f"{float(x):.2f}%"


print("== Bảng 1: ba mức lỗi ngang (10 KITTI sequences) ==")
for name, v in [("VO trần", L.VO_ERR), ("real time", L.RT_ERR),
                ("final map", L.MAP_ERR)]:
    print(f"{name:12s} {float(v):.2f} m  còn {pct(L.remaining(L.VO_ERR, v) * 100)} của VO")
print(f"VO->RT giảm {pct(L.reduction_pct(L.VO_ERR, L.RT_ERR))} "
      f"({float(L.factor(L.VO_ERR, L.RT_ERR)):.4f}x); "
      f"RT->map giảm thêm {pct(L.reduction_pct(L.RT_ERR, L.MAP_ERR))} "
      f"(thông tin tương lai); tổng {pct(L.reduction_pct(L.VO_ERR, L.MAP_ERR))} "
      f"({float(L.factor(L.VO_ERR, L.MAP_ERR)):.4f}x)")

print("\n== Bảng 2: khung ngoài hành lang OSM ==")
print(f"{float(L.OUT_BEFORE)}% -> {float(L.OUT_AFTER)}%: "
      f"-{float(L.OUT_BEFORE - L.OUT_AFTER)} điểm %, "
      f"còn {pct(L.remaining(L.OUT_BEFORE, L.OUT_AFTER) * 100)}, "
      f"{float(L.factor(L.OUT_BEFORE, L.OUT_AFTER)):.2f}x")

print("\n== Bảng 3: đồ chơi độ rộng hành lang (quỹ đạo cố định, lệch đều ±10 m) ==")
for hw in [F(3), F(635, 100), F(8), F(993, 100), F(10)]:
    print(f"nửa-rộng {float(hw):5.2f} m -> ngoài "
          f"{float(L.corridor_outside_share(hw, F(10))) * 100:.1f}%")

print("\n== Bảng 4: ORB-SLAM3 cùng tham số ==")
print(f"{float(L.ORB_BEFORE)} -> {float(L.ORB_AFTER)} m: giảm "
      f"{pct(L.reduction_pct(L.ORB_BEFORE, L.ORB_AFTER))} "
      f"({float(L.factor(L.ORB_BEFORE, L.ORB_AFTER)):.4f}x)")
print(f"sau hỗ trợ vẫn gấp {float(L.ORB_AFTER / L.RT_ERR):.4f}x lỗi real-time "
      f"chính và {float(L.ORB_AFTER / L.MAP_ERR):.4f}x lỗi final map; "
      f"abstract không nói 3,53 m thuộc lớp nào")

print("\n== Bảng 5: mismatch hai lần qua một nơi ==")
for name, b, a in [("mặt phẳng", L.PLANE_BEFORE, L.PLANE_AFTER),
                   ("cao độ", L.HEIGHT_BEFORE, L.HEIGHT_AFTER)]:
    print(f"{name:10s} {float(b):.2f} -> {float(a):.2f} m: giảm "
          f"{pct(L.reduction_pct(b, a))} ({float(L.factor(b, a)):.2f}x)")

print("\n== Bảng 6: trung bình 10 sequence che giấu gì ==")
for others in [F(1, 2), F(1), F(3, 2), F(2)]:
    print(f"9 sequence ở {float(others):.2f} m -> sequence còn lại "
          f"{float(L.mean_outlier(10, L.MAP_ERR, others)):.2f} m "
          f"vẫn trung bình 1,45 m")
lo, hi = L.factor_rounding_range(L.HEIGHT_BEFORE, L.HEIGHT_AFTER)
print(f"làm tròn: hệ số cao độ 154,33x thật ra nằm trong "
      f"[{float(lo):.2f}x, {float(hi):.2f}x]")
