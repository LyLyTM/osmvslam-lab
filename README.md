# osmvslam-lab

Kiểm chứng số học chính xác (Fraction) các con số trong abstract
**OSM-VSLAM: A General OpenStreetMap-Aided Framework for On-Road Stereo
Visual SLAM** (arXiv:2612.46086, Linglong Zhong, Guoqing Chen, nộp
29/12/2026). Chỉ đọc abstract chính thức, không chạy hệ thống gốc.
Thư viện chuẩn thuần, 11 test, benchmark 6 bảng.

## Abstract in gì

Khung hỗ trợ stereo visual SLAM trên đường bằng OpenStreetMap, "chỉ để
bản đồ ràng buộc những gì nó biết": lớp real-time dùng hướng đường, dây
cung giữa các điểm đường xa và hành lang lái một phía, ước lượng scale
odometry từ bản đồ; ràng buộc on-road riêng dần đưa pose đã xuất bản về
lại mặt đường mà không đụng estimator; lớp mapping song song giải lại
toàn bộ hành trình tới hiện tại nên khúc cua/vòng lặp khớp hình phía sau
sửa được cả đoạn đường phía trước. Front-end là SOFT2 cải tiến. Trên
**10 KITTI sequences** chạy online: lỗi ngang trung bình **4,99 m** (VO)
→ **2,33 m** real time → **1,45 m** final map; khung ngoài hành lang OSM
**36,5% → 0,7%**. Cùng tham số, lỗi ORB-SLAM3 **8,55 → 3,53 m**. Vòng lặp
+ chuỗi cao độ giảm mismatch hai lần qua một nơi **1,40 → 0,41 m** mặt
phẳng và **4,63 → 0,03 m** cao độ. Abstract không in: định nghĩa lỗi
(mean/RMS, cách căn chỉnh quỹ đạo), từng sequence/độ phân tán, độ rộng
hành lang giả định khi OSM thiếu bề rộng đường, tốc độ chạy/phần cứng,
3,53 m của ORB thuộc lớp real-time hay final map, số lần qua/mismatch
mẫu số.

## Phát hiện chính

1. **Một phần ba cải thiện headline là thông tin tương lai.** VO → real
   time giảm 53,31% (2,1416×) là phần dùng được ngay khi lái; 2,33 →
   1,45 m giảm thêm 37,77% chỉ có sau khi đã đi hết tuyến và khúc
   cua/vòng lặp phía sau sửa ngược đoạn trước. Tổng 70,94% (3,4414×)
   trộn một số online với một số offline.
2. **36,5% → 0,7% ngoài hành lang một phần đúng theo cấu trúc.** Ràng
   buộc on-road đưa pose xuất bản về mặt đường, nên tỉ lệ ngoài hành
   lang của chính pose đó không phải kiểm chứng độc lập. Thêm nữa độ
   rộng hành lang không in (OSM thường thiếu bề rộng — abstract tự
   nêu): đồ chơi lệch đều ±10 m, chỉ nới nửa-rộng hành lang 6,35 →
   9,93 m là tỉ lệ ngoài đi đúng 36,5% → 0,7% mà quỹ đạo không đổi.
   Con số có ý nghĩa khi kèm độ rộng; abstract không kèm.
3. **ORB-SLAM3: 3,53 m thuộc lớp nào không rõ, và kết luận đổi theo
   lớp.** Giảm 58,71% (2,4221×) là thật theo số in. Nhưng nền ORB tệ
   hơn VO chính 71,34%; sau hỗ trợ 3,53 m vẫn gấp 1,515× lỗi real-time
   chính (2,33 m) và 2,434× lỗi final map (1,45 m). Nếu 3,53 là
   real-time, khoảng cách front-end thu hẹp 71,3% → 51,5%; nếu là
   final map, khoảng cách nới thành 143,4%. "Cùng tham số" chứng minh
   tính tổng quát của khung, không chứng minh front-end nào cũng về
   cùng mức.
4. **Mismatch cao độ 154× là hệ số mong manh nhất.** 4,63 → 0,03 m giảm
   99,35%, nhưng làm tròn hai thập phân đặt hệ số thật trong
   [132,14×; 185,40×]. Nền cao độ tệ gấp 3,31 lần mặt phẳng
   (1,40 → 0,41 m, giảm 70,71%, 3,41×); sau sửa cao độ chỉ còn 7,32%
   của mặt phẳng — chuỗi cao độ gần như xóa hẳn một chiều, điều đáng
   ngờ cần số lần qua và phân bố, cả hai không in.
5. **Trung bình 10 sequence che giấu được một sequence xấu.** 9
   sequence ở 1,00 m + 1 sequence 5,50 m vẫn cho trung bình final map
   1,45 m; 9 ở 0,50 m + 1 ở 10,00 m cũng vậy. Ngược lại trung bình
   cũng ép cải thiện thật: nếu 9 sequence giữ nguyên mức VO 4,99 m thì
   sequence còn lại phải âm — không thể. Nhưng trọng số theo sequence
   hay theo khung, và độ phân tán, đều không in.
6. **Định nghĩa lỗi quyết định ý nghĩa scale.** Abstract nhấn mạnh
   scale bị bias bởi hiệu chuẩn/matching và khung ước lượng scale từ
   bản đồ; nhưng nếu lỗi ngang được tính sau căn chỉnh Sim(3) khớp
   scale tối ưu, phần lỗi scale bị căn chỉnh hấp thụ trước khi đo.
   Cách căn chỉnh không in nên không tách được bao nhiêu trong
   4,99 → 2,33 m là sửa scale thật.
7. **Điểm mạnh thật:** ba mức lỗi tách bạch VO/real-time/final thay vì
   chỉ in số đẹp nhất; thử front-end thứ hai với cùng tham số; và
   nguyên tắc "bản đồ chỉ ràng buộc điều nó biết" tự thừa nhận đường
   thẳng dài không nói gì về quãng đường — giới hạn quan sát được nêu
   thẳng trong abstract.

## Chạy

```bash
python3 -m unittest -v   # 11 test
python3 benchmark.py     # 6 bảng
```

## English summary

Exact-arithmetic (Fraction) audit of the numbers in the abstract of
arXiv:2612.46086 (OSM-aided stereo visual SLAM). The 4.99 → 2.33 m
real-time improvement (−53.31%) is the online part; the further drop to
1.45 m (−37.77%) uses future bends/loops, so the headline −70.94% mixes
online and offline numbers. The 36.5% → 0.7% outside-corridor share is
partly true by construction (an on-road constraint moves the published
pose onto the road) and depends on an unreported corridor width: in a
uniform-offset toy, widening the half-width 6.35 → 9.93 m reproduces
36.5% → 0.7% with no trajectory change. ORB-SLAM3's 8.55 → 3.53 m does
not state which layer it belongs to, and 3.53 m remains 1.515× the main
front-end's real-time error. The 154× height-mismatch factor is rounding
fragile ([132×, 185×]). No per-sequence spread, error definition, or
trajectory-alignment method appears in the abstract.
