"""Kiểm chứng số học chính xác (Fraction) abstract arXiv:2612.46086.

OSM-VSLAM: A General OpenStreetMap-Aided Framework for On-Road Stereo
Visual SLAM (Lingtong Zhong, Guoqing Chen, nộp 29/12/2026).
Chỉ dùng số in trong abstract chính thức; không chạy hệ thống gốc.
"""
from fractions import Fraction as F

# --- Số in trong abstract ---
VO_ERR = F(499, 100)        # m, visual odometry (SOFT2 cải tiến)
RT_ERR = F(233, 100)        # m, real time
MAP_ERR = F(145, 100)       # m, final map trajectory
OUT_BEFORE = F(365, 10)     # % khung ngoài hành lang OSM
OUT_AFTER = F(7, 10)        # %
ORB_BEFORE = F(855, 100)    # m, ORB-SLAM3 odometry
ORB_AFTER = F(353, 100)     # m, cùng tham số (abstract không nói lớp nào)
PLANE_BEFORE = F(140, 100)  # m, mismatch hai lần qua một nơi, mặt phẳng
PLANE_AFTER = F(41, 100)
HEIGHT_BEFORE = F(463, 100) # m, cao độ
HEIGHT_AFTER = F(3, 100)
N_SEQUENCES = 10            # KITTI sequences


def remaining(before, after):
    """Tỉ lệ còn lại after/before."""
    return after / before


def reduction_pct(before, after):
    return (1 - after / before) * 100


def factor(before, after):
    """Hệ số cải thiện before/after."""
    return before / after


def rounding_interval(value, decimals):
    """Khoảng giá trị thật tương thích làm tròn `decimals` chữ số thập phân."""
    half = F(1, 2 * 10 ** decimals)
    return value - half, value + half


def factor_rounding_range(before, after, decimals=2):
    b_lo, b_hi = rounding_interval(before, decimals)
    a_lo, a_hi = rounding_interval(after, decimals)
    return b_lo / a_hi, b_hi / a_lo


def mean_outlier(n, mean, others):
    """Giá trị của 1 phần tử còn lại khi n-1 phần tử bằng `others` và
    trung bình toàn bộ là `mean` (đồ chơi che giấu của trung bình)."""
    return n * mean - (n - 1) * others


def corridor_outside_share(half_width, spread):
    """Đồ chơi: sai lệch ngang phân bố đều trên [-spread, spread];
    tỉ lệ ngoài hành lang nửa-rộng half_width."""
    if half_width >= spread:
        return F(0)
    return 1 - half_width / spread
