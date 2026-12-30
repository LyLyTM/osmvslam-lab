import unittest
from fractions import Fraction as F

import osmvslam_lab as L


class TestOsmVslam(unittest.TestCase):
    def test_realtime_step(self):
        self.assertEqual(L.remaining(L.VO_ERR, L.RT_ERR), F(233, 499))
        self.assertAlmostEqual(float(L.reduction_pct(L.VO_ERR, L.RT_ERR)),
                               53.3066, places=4)
        self.assertAlmostEqual(float(L.factor(L.VO_ERR, L.RT_ERR)),
                               2.1416, places=4)

    def test_map_step_is_future_information(self):
        # 2,33 -> 1,45: phần cải thiện chỉ có sau khi đã đi hết tuyến
        self.assertAlmostEqual(float(L.reduction_pct(L.RT_ERR, L.MAP_ERR)),
                               37.7682, places=4)
        self.assertEqual(L.RT_ERR - L.MAP_ERR, F(88, 100))

    def test_overall(self):
        self.assertAlmostEqual(float(L.reduction_pct(L.VO_ERR, L.MAP_ERR)),
                               70.942, places=3)
        self.assertAlmostEqual(float(L.factor(L.VO_ERR, L.MAP_ERR)),
                               3.4414, places=4)

    def test_corridor_share(self):
        self.assertEqual(L.OUT_BEFORE - L.OUT_AFTER, F(358, 10))  # 35,8 điểm %
        self.assertAlmostEqual(float(L.factor(L.OUT_BEFORE, L.OUT_AFTER)),
                               52.1429, places=4)
        self.assertAlmostEqual(
            float(L.reduction_pct(L.OUT_BEFORE, L.OUT_AFTER)),
            98.0822, places=4)

    def test_orb_step(self):
        self.assertAlmostEqual(float(L.reduction_pct(L.ORB_BEFORE, L.ORB_AFTER)),
                               58.7135, places=4)
        self.assertAlmostEqual(float(L.factor(L.ORB_BEFORE, L.ORB_AFTER)),
                               2.4221, places=4)

    def test_orb_after_still_behind_soft2_realtime(self):
        # 3,53 m sau hỗ trợ vẫn tệ hơn 2,33 m real-time của front-end chính
        self.assertAlmostEqual(float(L.ORB_AFTER / L.RT_ERR), 1.515, places=3)
        self.assertAlmostEqual(float(L.ORB_AFTER / L.MAP_ERR), 2.4345, places=4)
        # nhưng tốt hơn VO trần 4,99 m
        self.assertLess(L.ORB_AFTER, L.VO_ERR)

    def test_frontend_gap_widens_or_shrinks_depends_on_layer(self):
        # nền: ORB tệ hơn VO chính 71,34%
        self.assertAlmostEqual(float(L.ORB_BEFORE / L.VO_ERR), 1.7134, places=4)
        # nếu 3,53 là real-time: khoảng cách còn 51,5%; nếu là final map: 143,4%
        self.assertAlmostEqual(float(L.ORB_AFTER / L.RT_ERR - 1) * 100,
                               51.5021, places=4)
        self.assertAlmostEqual(float(L.ORB_AFTER / L.MAP_ERR - 1) * 100,
                               143.4483, places=4)

    def test_mismatch_plane_vs_height(self):
        self.assertAlmostEqual(
            float(L.reduction_pct(L.PLANE_BEFORE, L.PLANE_AFTER)),
            70.7143, places=4)
        self.assertAlmostEqual(
            float(L.reduction_pct(L.HEIGHT_BEFORE, L.HEIGHT_AFTER)),
            99.3521, places=4)
        self.assertAlmostEqual(float(L.factor(L.HEIGHT_BEFORE, L.HEIGHT_AFTER)),
                               154.3333, places=4)
        # nền cao độ tệ gấp 3,31 lần mặt phẳng; sau sửa chỉ còn 7,32%
        self.assertAlmostEqual(float(L.HEIGHT_BEFORE / L.PLANE_BEFORE),
                               3.3071, places=4)
        self.assertAlmostEqual(float(L.HEIGHT_AFTER / L.PLANE_AFTER),
                               0.0732, places=4)

    def test_mean_over_10_sequences_hides_outlier(self):
        # 9 sequence ở 1,00 m + 1 sequence 5,50 m vẫn cho trung bình 1,45 m
        self.assertEqual(L.mean_outlier(10, L.MAP_ERR, F(1)), F(11, 2))
        # 9 sequence không đổi so VO (4,99) + 1 sequence âm là bất khả thi:
        # trung bình 1,45 ép ít nhất phần lớn sequence phải cải thiện thật
        self.assertLess(L.mean_outlier(10, L.MAP_ERR, L.VO_ERR), 0)

    def test_corridor_width_toy(self):
        # sai lệch đều ±10 m: hành lang nửa-rộng 6,35 m -> 36,5% ngoài;
        # nới nửa-rộng lên 9,93 m -> 0,7% ngoài mà quỹ đạo không đổi chút nào
        self.assertEqual(L.corridor_outside_share(F(635, 100), F(10)),
                         F(365, 1000))
        self.assertEqual(L.corridor_outside_share(F(993, 100), F(10)),
                         F(7, 1000))

    def test_rounding_ranges(self):
        lo, hi = L.factor_rounding_range(L.VO_ERR, L.MAP_ERR)
        self.assertAlmostEqual(float(lo), 3.4261, places=4)
        self.assertAlmostEqual(float(hi), 3.4567, places=4)
        # 0,03 m cao độ: làm tròn 2 thập phân cho hệ số 154x dao động lớn
        lo, hi = L.factor_rounding_range(L.HEIGHT_BEFORE, L.HEIGHT_AFTER)
        self.assertAlmostEqual(float(lo), 132.1429, places=4)
        self.assertAlmostEqual(float(hi), 185.4, places=4)


if __name__ == "__main__":
    unittest.main()
