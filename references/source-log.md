# Source log — B-T7

Ngày chạy: `2026-12-31` (UTC+7).  
Protocol: `references/chien-luoc-tim-kiem.md`.  
Chỉ ghi số kết quả và quyết định sau khi mở nguồn. Snippet không dùng làm bằng chứng.

B-T2 sàng lại toàn bộ S1 (90) và S2 (28). B-T3 mở MEDLINE cho 30 PMID còn `pending` sau B-T2. B-T4 ghi quyết định người dùng bỏ qua bài tiếng Việt khi toàn văn không lấy được. B-T5 rút danh mục còn tối đa 30 nguồn đã xác minh. B-T6 tìm lại nguồn tiếng Việt trước khi chốt danh mục tối đa 30.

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
| S9 | Quyết định người dùng B-T4 | Bỏ qua bài tiếng Việt khi toàn văn không lấy được | — | Không mở lại toàn văn đã thất bại; không trích; gỡ bib nếu chỉ có danh mục/mục lục |
| S10 | Rút gọn B-T5 | Giữ nguồn đã xác minh, tối đa 30 | 30 | Giữ 2 nguồn tiếng Việt đã xác minh; gỡ 50 khóa kém then chốt hơn |
| S11 | NCBI E-utilities PubMed | `tamsulosin AND (Vietnam[Affiliation] OR Vietnamese[Language] OR Hanoi[Affiliation] OR "Da Nang"[Affiliation] OR "Can Tho"[Affiliation] OR Hue[Affiliation])` | 1 | PMID 41914321; BPH / nguy cơ đái tháo đường; exclude |
| S12 | NCBI E-utilities PubMed | `(ureteral OR ureteric) AND (tamsulosin OR expulsive) AND Vietnamese[Language]` | 0 | Không có bản ghi |
| S13 | NCBI E-utilities PubMed | `ureteral stones AND Vietnam[Affiliation]` | 7 | Đã mở esummary; loại vì phẫu thuật, thành phần sỏi, ca bệnh, hoặc không phải sỏi niệu quản |
| S14 | Tạp chí Y Dược học Cần Thơ | `https://tapchi.ctump.edu.vn/index.php/ctump/search/search?query=tamsulosin` | 3 | Chỉ 1 bài sỏi niệu quản: `dang2023tamsulosin`. Hai bài còn lại là BPH |
| S15 | Tạp chí Y học Việt Nam | Trang số Tập 496 Số 2 (2020): `https://tapchiyhocvietnam.vn/index.php/vmj/issue/view/73` và PDF cả số `.../article/download/2851/2645` | 1 bài tamsulosin trên PDF 342 trang | Xác minh Trịnh Anh Tuấn, Vũ Nguyễn Khải Ca, trang 245–248. Không thấy DOI |
| S16 | Tạp chí Y học Việt Nam | Kho lưu trang 8–12; tìm Tập 445 (2016) | Không thấy số 445 | Kho lưu đã mở dừng ở Tập 450 Số 1 (2017). Không trích bài Huế 2016 |
| S17 | Tạp chí Y học Việt Nam | PDF chính thức 7 số chuyên đề Hội Tiết niệu 2021–2024 | 7 PDF | Không thấy chữ tamsulosin. Các chỗ khớp alpha-blocker là LUTS/BPH hoặc thượng thận |
| S18 | CTUMP / JMP Huế / VJOL / YH TP.HCM | Tìm tamsulosin và sỏi niệu quản | Không thêm bài MET đã mở | JMP: không thấy bài tamsulosin sỏi niệu quản. Đào Quang Oánh 2018 đã mở PDF; chủ đề nội soi, không bib MET |
| S19 | Tái mở B-T6 | HMU, Duy Tân, CSDL Huế, yhth.vn, nckh.net, DLU | Không mở được toàn văn chính thức | Giữ skip. Không trích danh mục |

## 2. Sàng lọc

Quyết định: `include` = đã mở MEDLINE hoặc toàn văn và đưa bib; `pending` = tiêu đề khớp hoặc danh mục đã thấy nhưng chưa mở đủ để bib/trích kết quả; `skip` = người dùng bỏ qua vì toàn văn không lấy được; `exclude` = loại theo protocol; `trung` = đã có ở B-T1 hoặc trùng DOI.

### 2.1. Nguồn B-T1 giữ nguyên

| Ref ID | Nguồn | Quyết định | Bib key | Xác minh B-T2 |
| --- | --- | --- | --- | --- |
| R01–R15 | EAU, VUNA, RCT/tổng quan then chốt, Đà Nẵng 2023 | include | xem B-T1 | B-T4 mở lại PDF VUNA và trang tạp chí Đà Nẵng; các nguồn B-T1 khác giữ bib |
| R16 | Bùi Văn Chiến 2014 | skip | — | Toàn văn không lấy được. Gỡ `buichien2014tamsulosin`. Không trích |
| R17 | Đàm Trung Kiên HMU | skip | — | PDF Restricted Access. Gỡ `damkien2020tamsulosin`. Không trích |
| R18 | Trịnh Anh Tuấn luận văn HMU | skip | — | PDF Restricted Access. Gỡ `trinhtuan2020luanvan`. Không trích |
| R19 | Trịnh Anh Tuấn bài tạp chí 2020 | include | trinhtuan2020tamsulosin | B-T6 mở trang số và PDF cả số chính thức Tập 496 Số 2 (2020), trang 245–248 |
| R20 | Lê Đình Khánh Huế 2016 | skip | — | Không có trang nhà xuất bản đã mở. Không bib. Không trích |
| R21 | Nguyễn Đức Cường 2010 | exclude | — | Sau tán sỏi ngoài cơ thể |
| R22 | Mai Hoàng Dương BSNT 2017 | skip | — | Chỉ danh mục; toàn văn chưa mở. Không bib. Không trích |
| R23 | Khalid BMC Urol 2026 | include | khalid2026silodosin | MEDLINE PMID 43035721 + trang Springer + PMC |
| R24 | Hasan Urol Int 2026 | include | hasan2026cetirizine | MEDLINE PMID 42900654. PMID 43109749 cùng DOI, không tạo bib thứ hai |
| R25 | Ilic Healthcare 2026 | exclude | — | Trẻ em; MEDLINE PMID 43028653 |
| R26 | Park Vet Sci 2026 | exclude | — | Chó; MEDLINE PMID 41600725 |
| R27 | nckh.net | skip | — | 403; toàn văn không lấy được. `CHƯA XÁC MINH`. Không bib. Không trích |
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

## 3. Đếm danh mục bib sau B-T7

- Tổng entry `library.bib`: 30
- Tiếng Việt đã xác minh: 3 (`vuna2015soi`, `dang2023tamsulosin`, `trinhtuan2020tamsulosin`) → 3/30 = 10%
- B-T5 còn 30 entry, tiếng Việt 2/30. B-T6 thêm 1 nguồn tiếng Việt đã xác minh và gỡ `desio2006tamsulosin`. B-T7 không thêm nguồn.
- ADR-008 yêu cầu tiếng Việt ≥ 20% danh mục cuối. 3/30 chưa đạt. Không dùng bài chưa lấy toàn văn để đủ tỷ lệ.
- Người dùng chấp nhận đóng Phase B dù 3/30. Waiver ghi tại ADR-008 mục B-T7.

## 3.1. Khóa giữ trong bib B-T6

`vuna2015soi`, `dang2023tamsulosin`, `trinhtuan2020tamsulosin`, `eau2026urolithiasis`, `pickard2015suspend`, `furyk2016dust`, `ye2018tamsulosin`, `meltzer2018tamsulosin`, `vincendeau2010tamsulosin`, `abdelmeguid2010tamsulosin`, `hermanns2009tamsulosin`, `ferre2009tamsulosin`, `alansari2010tamsulosin`, `ochoa2011tamsulosin`, `erdogan2024duration`, `lojanapiwat2008tamsulosin`, `sayed2008tamsulosin`, `astroza2019tamsulosin`, `nuraj2017tamsulosin`, `campschroer2018alpha`, `hollingsworth2016alpha`, `wang2017tamsulosin`, `cui2019tamsulosin`, `tao2019tamsulosin`, `malo2014tamsulosin`, `yang2026tamsulosin`, `kroczak2017met`, `lu2012tamsulosin`, `sun2019tamsulosin`, `benitez2015tamsulosin`.

Các khóa đã xác minh nhưng gỡ khỏi bib ghi tại `evidence-matrix.md`. Bảng sàng PubMed phía trên giữ lịch sử include trước khi rút gọn.

## 4. Toàn văn tiếng Việt không lấy được — đã bỏ qua

| Nguồn | Kết quả mở trước B-T4 | Quyết định B-T4 |
| --- | --- | --- |
| HMU hmu/993 PDF | Restricted Access | skip; gỡ bib |
| HMU hmu/3439 PDF | Restricted Access | skip; gỡ bib |
| Duy Tân Bùi 2014 | Danh mục mở; toàn văn không có trên trang | skip; gỡ bib |
| HMTU Y học thực hành 2014 | Trang bộ sưu tập chỉ liệt kê số 1 và số 4 | skip |
| thuvienso Trịnh 2020 | Bản trích thứ cấp; không dùng làm bằng chứng | Không dùng trang này. B-T6 xác minh bằng PDF cả số chính thức |
| CSDL Huế 22409 | Vẫn `Tạp chí Trong nước`; không toàn văn | skip; không bib |
| humed danh mục BSNT 2017 | Có tên đề tài Mai Hoàng Dương; không toàn văn | skip; không bib |
| nckh.net | 403 | skip; không bib |
| scholar.dlu.edu.vn handle 223733 | Timeout 504 | skip; không bib |

## 5. Quyết định người dùng

Người dùng chọn bỏ qua bài tiếng Việt khi toàn văn không lấy được. Phase B chỉ dùng nguồn đã xác minh. Không trích toàn văn chưa mở.

B-T5: người dùng yêu cầu rà thư mục, giữ nguồn quan trọng, tối đa 30, giữ càng nhiều nguồn tiếng Việt đã xác minh càng tốt. Đã giữ cả 2 nguồn tiếng Việt đã xác minh lúc đó. Cổng B không đóng vì ADR-008 chưa đạt.

B-T6: người dùng nêu bài Đà Nẵng 2023 và yêu cầu tìm lại bài tiếng Việt trước khi chốt danh mục 30. Đã mở lại trang và PDF Cần Thơ. Đã xác minh thêm bài Trịnh 2020 trên PDF cả số chính thức. Không trích bản ghi chỉ có danh mục. Cổng B không đóng vì ADR-008 chưa đạt.

B-T7: người dùng chấp nhận đóng Phase B dù tiếng Việt 3/30, dưới mức 20%. Đã ghi waiver. Bib 30 entry, matrix, gap và 30 khóa citeproc giải được. Cổng B đóng. Không sang Phase C.
