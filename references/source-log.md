# Source log — B-T3

Ngày chạy: `2026-12-31` (UTC+7).  
Protocol: `references/chien-luoc-tim-kiem.md`.  
Chỉ ghi số kết quả và quyết định sau khi mở nguồn. Snippet không dùng làm bằng chứng.

B-T2 sàng lại toàn bộ S1 (90) và S2 (28). B-T3 mở MEDLINE cho 30 PMID còn `pending` sau B-T2.

## 1. Lần tìm

| ID | Backend | Query / URL | Số kết quả ghi nhận | Ghi chú |
| --- | --- | --- | --- | --- |
| S1 | NCBI E-utilities PubMed | `tamsulosin[Title] AND distal ureteral stone` | 90 | B-T2 lấy đủ 90 PMID; esummary + MEDLINE khi đưa vào bib |
| S2 | NCBI E-utilities PubMed | `(tamsulosin) AND (medical expulsive) AND (distal ureter)` | 28 | Sàng đủ 28; trùng S1 ghi một lần |
| S3 | NCBI E-utilities PubMed | `tamsulosin[Title] AND (Vietnam OR Vietnamese OR Da Nang OR Hanoi)` | 0 | Không chạy lại trong B-T2; giữ kết quả B-T1 |
| S4 | Uroweb | EAU 2026 | 1 | Đã mở ở B-T1 |
| S5 | Web / MEDLINE | Ứng viên web B-T1 còn pending | — | Mở lại nếu trang còn mở được |
| S6 | Web | Nghiên cứu Việt Nam tamsulosin sỏi niệu quản | — | Thử lại toàn văn pending |
| S7 | Tái mở | MEDLINE/PMC/Springer các PMID đưa vào bib B-T2 | — | Chỉ bib sau khi mở |
| S8 | NCBI E-utilities PubMed MEDLINE | 30 PMID `pending` sau B-T2 | 30 bản ghi MEDLINE | B-T3; chỉ bib khi xác minh và liên quan sỏi ra / tamsulosin / MET |

## 2. Sàng lọc

Quyết định: `include` = đã mở MEDLINE hoặc toàn văn và đưa bib; `pending` = tiêu đề khớp hoặc danh mục đã thấy nhưng chưa mở đủ để bib/trích kết quả; `exclude` = loại theo protocol; `trung` = đã có ở B-T1 hoặc trùng DOI.

### 2.1. Nguồn B-T1 giữ nguyên

| Ref ID | Nguồn | Quyết định | Bib key | Xác minh B-T2 |
| --- | --- | --- | --- | --- |
| R01–R15 | EAU, VUNA, RCT/tổng quan then chốt, Đà Nẵng 2023 | include | xem B-T1 | Không mở lại toàn bộ; giữ bib B-T1 |
| R16 | Bùi Văn Chiến 2014 | pending | buichien2014tamsulosin | Mở lại Detail/4920. HMTU 2014 chỉ thấy số 1 và số 4; số 12 (943) chưa mở |
| R17 | Đàm Trung Kiên HMU | pending | damkien2020tamsulosin | Mục lục mở lại; PDF Restricted Access |
| R18 | Trịnh Anh Tuấn luận văn HMU | pending | trinhtuan2020luanvan | Mục lục mở lại; PDF Restricted Access |
| R19 | Trịnh Anh Tuấn bài tạp chí 2020 | pending | — | Mở lại thuvienso.net; trang nhà xuất bản chưa mở. Không bib |
| R20 | Lê Đình Khánh Huế 2016 | pending | — | CSDL Huế vẫn ghi tên tạp chí `Tạp chí Trong nước`. Thông báo thư viện Thái Bình nêu Tạp chí Y học Việt Nam tập 445, trang 94, nhưng không phải trang nhà xuất bản. Không bib |
| R21 | Nguyễn Đức Cường 2010 | exclude | — | Sau tán sỏi ngoài cơ thể |
| R22 | Mai Hoàng Dương BSNT 2017 | pending | — | Mở danh mục humed; toàn văn chưa mở |
| R23 | Khalid BMC Urol 2026 | include | khalid2026silodosin | MEDLINE PMID 43035721 + trang Springer + PMC |
| R24 | Hasan Urol Int 2026 | include | hasan2026cetirizine | MEDLINE PMID 42900654. PMID 43109749 cùng DOI, không tạo bib thứ hai |
| R25 | Ilic Healthcare 2026 | exclude | — | Trẻ em; MEDLINE PMID 43028653 |
| R26 | Park Vet Sci 2026 | exclude | — | Chó; MEDLINE PMID 41600725 |
| R27 | nckh.net | pending | — | WebFetch 403; curl 403. `CHƯA XÁC MINH` |
| R28 | BV Đa khoa Đông Anh | exclude | — | Không tìm thấy nguồn công khai |

### 2.2. PubMed S1 — 90 PMID

| PMID | Quyết định | Bib key | Lý do ngắn |
| --- | --- | --- | --- |
| 43109749 | trung | hasan2026cetirizine | Cùng DOI với 42900654 |
| 43035721 | include | khalid2026silodosin | MEDLINE + toàn văn Springer |
| 43028653 | exclude | — | Trẻ em |
| 42900654 | include | hasan2026cetirizine | MEDLINE; có nhánh tamsulosin 0,4 mg |
| 42667316 | include | mohsenirad2026tolterodine | MEDLINE; có nhánh tamsulosin đơn thuần |
| 41600725 | exclude | — | Thú y |
| 40458580 | include | ebrahimpour2025met | MEDLINE tổng quan |
| 40200974 | include | kazemi2025dexamethasone | MEDLINE; có nhánh tamsulosin |
| 38873423 | include | sun2024tadalafil | MEDLINE tổng quan |
| 37903004 | include | belkovsky2023tadalafil | MEDLINE tổng quan |
| 36924384 | include | abdelaal2023met | MEDLINE; có nhánh tamsulosin |
| 36288181 | exclude | — | Mèo |
| 35108791 | exclude | — | Tamsulosin trước nội soi |
| 34610178 | include | gok2021gilaburu | MEDLINE; có nhánh tamsulosin |
| 34430398 | exclude | — | Sinh lý co bóp niệu quản |
| 34320713 | include | gur2021met | MEDLINE; có nhánh tamsulosin |
| 34260175 | include | falahatkar2021tamsulosin | MEDLINE; có nhánh tamsulosin và giả dược |
| 33524970 | exclude | — | Trẻ em |
| 33294076 | exclude | — | Sau tán sỏi ngoài cơ thể |
| 33235880 | exclude | — | Trẻ em, trước nội soi |
| 33102720 | exclude | — | Báo cáo priapism |
| 31777212 | include | astroza2019tamsulosin | MEDLINE; DOI không thấy |
| 31537025 | include | kucukpolat2022tamsulosin | MEDLINE; có nhánh tamsulosin |
| 31009296 | exclude | — | Comment |
| 31004338 | include | tao2019tamsulosin | MEDLINE + Europe PMC |
| 30227429 | include | palmisano2019bromelain | MEDLINE; có nhánh tamsulosin |
| 30025399 | include | gharib2018silodosin | MEDLINE; có nhánh tamsulosin |
| 29974727 | include | celik2018tadalafil | MEDLINE; có nhánh tamsulosin |
| 29753393 | exclude | — | Thư trả lời Ye 2018 |
| 29724501 | exclude | — | Thư |
| 29685645 | exclude | — | Thư |
| 29571574 | exclude | — | Thư |
| 29472142 | exclude | — | Thư |
| 29348991 | include | arda2017silodosin | MEDLINE; tỷ lệ từng nhóm không có trên tóm tắt |
| 29342412 | exclude | — | Thư |
| 29331215 | exclude | — | Thư |
| 29309472 | exclude | — | PURL/comment |
| 29186989 | exclude | — | EPVL kết hợp tamsulosin |
| 29137830 | trung | ye2018tamsulosin | Đã bib B-T1 |
| 28791244 | include | singal2017alfuzosin | MEDLINE; S2 |
| 28790547 | include | nuraj2017tamsulosin | MEDLINE |
| 27617317 | include | kc2016tadalafil | MEDLINE |
| 27099471 | include | wang2016nifedipine | MEDLINE |
| 26194935 | trung | furyk2016dust | Đã bib B-T1 |
| 26182736 | include | ahmad2015tamsulosin | MEDLINE; DOI không thấy |
| 25982524 | include | benitez2015tamsulosin | MEDLINE |
| 25608452 | exclude | — | Comment |
| 25530364 | include | kumar2015met | MEDLINE |
| 25363178 | include | alizadeh2014tamsulosin | MEDLINE; số liệu tóm tắt mâu thuẫn |
| 25238492 | include | balci2014nifedipine | MEDLINE |
| 25198942 | include | dellatti2015silodosin | MEDLINE; phương pháp ghi proximal, tiêu đề ghi distal |
| 25017589 | include | imperatore2014silodosin | MEDLINE |
| 24894533 | include | jayant2014tadalafil | MEDLINE; có nhánh tamsulosin |
| 24852587 | include | malo2014tamsulosin | MEDLINE |
| 24372674 | exclude | — | Sỏi đoạn gần |
| 26558112 | include | gandhi2013nifedipine | MEDLINE; mỗi nhóm có prednisolone |
| 23700496 | include | kumar2013naftopidil | MEDLINE; tamsulosin kết hợp prednisolone |
| 22739357 | include | lu2012tamsulosin | MEDLINE |
| 22099477 | exclude | — | Trẻ em |
| 21858663 | include | elgamal2012citrate | MEDLINE; có nhánh tamsulosin |
| 21845472 | include | zhou2011naftopidil | MEDLINE |
| 21516496 | include | ochoa2011tamsulosin | MEDLINE |
| 21149761 | trung | vincendeau2010tamsulosin | Đã bib B-T1 |
| 21083640 | include | ye2011nifedipine | MEDLINE |
| 20882156 | include | griwan2010tamsulosin | MEDLINE; tỷ lệ từng nhóm không có trên tóm tắt |
| 20566010 | trung | abdelmeguid2010tamsulosin | Đã bib B-T1 |
| 20535638 | include | aldemir2011rowatinex | MEDLINE; tỷ lệ từng nhóm không có trên tóm tắt |
| 20414396 | include | ahmed2010alfuzosin | MEDLINE |
| 20389151 | include | arrabal2010tamsulosin | MEDLINE |
| 20182703 | exclude | — | Sỏi đoạn gần |
| 20109697 | include | alansari2010tamsulosin | MEDLINE |
| 19827185 | exclude | — | MEDLINE: tamsulosin sau tán sỏi ngoài cơ thể |
| 19819530 | exclude | — | Hỗ trợ sau nội soi tán sỏi |
| 19545274 | exclude | — | Thư |
| 19493392 | include | zhang2009eswl | MEDLINE; DOI không thấy; có nhánh tamsulosin, không phải hỗ trợ sau tán |
| 19375849 | include | hermanns2009tamsulosin | MEDLINE |
| 19200622 | include | ferre2009tamsulosin | MEDLINE |
| 19159408 | include | porpiglia2009secondcycle | MEDLINE; chu kỳ hai, liên quan hạn chế |
| 18534135 | include | lojanapiwat2008tamsulosin | MEDLINE |
| 17853008 | include | sayed2008tamsulosin | MEDLINE |
| 17445639 | include | erturhan2007tolterodine | MEDLINE; tỷ lệ từng nhóm không có trên tóm tắt |
| 17396251 | exclude | — | Sau tán sỏi ngoài cơ thể |
| 16903816 | exclude | — | Sinh lý co bóp |
| 16574310 | include | porpiglia2006steroids | MEDLINE; có nhánh tamsulosin |
| 16426124 | include | desio2006tamsulosin | MEDLINE |
| 16317534 | include | autorino2005tamsulosin | MEDLINE; tóm tắt là thử nghiệm 64 người |
| 16230122 | include | dellabella2005steroids | MEDLINE; có nhánh tamsulosin đơn thuần |
| 16158745 | include | avdoshin2005tamsulosin | MEDLINE tiếng Nga; DOI không thấy |
| 15947613 | include | dellabella2005tamsulosin | MEDLINE; mỗi nhóm có corticosteroid |
| 15596181 | include | kupeli2004tamsulosin | MEDLINE; có nhóm MET không tán; liên quan hạn chế |

### 2.3. PubMed S2 — PMID chưa nằm ở bảng 2.2

| PMID | Quyết định | Bib key | Lý do ngắn |
| --- | --- | --- | --- |
| 43028653 | exclude | — | Trùng S1; trẻ em |
| 42667316 | include | mohsenirad2026tolterodine | Trùng S1 |
| 40256299 | include | reda2024tadalafil | MEDLINE; không có nhánh tamsulosin đơn thuần; tóm tắt kết quả không khớp phương pháp |
| 38520492 | include | erdogan2024duration | MEDLINE + PMC toàn văn |
| 38249979 | exclude | — | Tổng quan mirabegron |
| 36824112 | exclude | — | Tổng quan silodosin, không lấy làm nguồn tamsulosin chính |
| 35498769 | exclude | — | Trẻ em |
| 35100594 | exclude | — | Mirabegron |
| 34909308 | exclude | — | Hoạt động tình dục so với thuốc chẹn alpha |
| 34003612 | include | sharma2022alphablockers | MEDLINE |
| 33825273 | include | sharma2021metdrugs | MEDLINE |
| 33524970 | exclude | — | Trùng S1; trẻ em |
| 32306948 | exclude | — | Procalcitonin dự báo sỏi ra |
| 31025078 | exclude | — | CRP và yếu tố liên quan sỏi ra |
| 30227429 | include | palmisano2019bromelain | Trùng S1 |
| 29892490 | include | rahman2018silodosin | MEDLINE; có nhánh tamsulosin |
| 29633795 | include | senturk2018alphablockers | MEDLINE |
| 29348991 | include | arda2017silodosin | Trùng S1 |
| 28791244 | include | singal2017alfuzosin | Trùng S1 |
| 28261676 | exclude | — | Tổng quan PDE5 |
| 28247325 | include | kroczak2017met | MEDLINE tổng quan MET |
| 26966587 | include | elgalaly2016silodosin | MEDLINE |
| 26244843 | exclude | — | Tổng quan alfuzosin |
| 26182736 | include | ahmad2015tamsulosin | Trùng S1 |
| 26558112 | include | gandhi2013nifedipine | Trùng S1 |
| 17396251 | exclude | — | Trùng S1 |
| 16574310 | include | porpiglia2006steroids | Trùng S1 |
| 16317534 | include | autorino2005tamsulosin | Trùng S1 |

## 3. Đếm tạm danh mục bib

- Tổng entry `library.bib`: 83
- Tiếng Việt: 5 (`vuna2015soi`, `dang2023tamsulosin`, `buichien2014tamsulosin`, `damkien2020tamsulosin`, `trinhtuan2020luanvan`) → 5/83 ≈ 6,0%
- Chưa đạt ≥ 20% tiếng Việt. Phase B chưa đóng; không thêm nguồn tiếng Việt khi toàn văn chưa mở.
- Sau B-T2, tiếng Việt là 5/54; B-T3 không thêm nguồn tiếng Việt.

## 4. Toàn văn pending đã thử lại

| Nguồn | Kết quả mở |
| --- | --- |
| HMU hmu/993 PDF | Restricted Access |
| HMU hmu/3439 PDF | Restricted Access |
| Duy Tân Bùi 2014 | Danh mục mở; toàn văn không có trên trang |
| HMTU Y học thực hành 2014 | Trang bộ sưu tập chỉ liệt kê số 1 và số 4 |
| thuvienso Trịnh 2020 | Bản trích thứ cấp; không dùng số liệu làm bằng chứng bib |
| CSDL Huế 22409 | Vẫn `Tạp chí Trong nước`; không toàn văn |
| humed danh mục BSNT 2017 | Có tên đề tài Mai Hoàng Dương; không toàn văn |
| nckh.net | 403 |
| scholar.dlu.edu.vn handle 223733 | Timeout 504 |
