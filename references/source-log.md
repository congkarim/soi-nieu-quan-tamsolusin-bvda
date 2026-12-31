# Source log — B-T1

Ngày chạy: `2026-12-31` (UTC+7).  
Protocol: `references/chien-luoc-tim-kiem.md`.  
Chỉ ghi số kết quả và quyết định sau khi mở nguồn. Snippet không dùng làm bằng chứng.

## 1. Lần tìm

| ID | Backend | Query / URL | Số kết quả ghi nhận | Ghi chú |
| --- | --- | --- | --- | --- |
| S1 | NCBI E-utilities PubMed | `tamsulosin[Title] AND distal ureteral stone` | 90 | Lấy 20 PMID đầu để sàng tiêu đề |
| S2 | NCBI E-utilities PubMed | `(tamsulosin) AND (medical expulsive) AND (distal ureter)` | 28 | Sàng tiêu đề |
| S3 | NCBI E-utilities PubMed | `tamsulosin[Title] AND (Vietnam OR Vietnamese OR Da Nang OR Hanoi)` | 0 | Không có bản ghi PubMed khớp |
| S4 | Uroweb | https://uroweb.org/guidelines/urolithiasis và chương Guidelines, Citation, Summary 2026; PDF EAU 2026 | 1 hướng dẫn | Đã mở |
| S5 | Web | EAU 2026; tamsulosin distal ureteral stones MET | Ứng viên gồm EAU, BMC Urology 2026 silodosin vs tamsulosin | BMC: metadata PubMed PMID 43035721; toàn văn chưa trích cho bib B-T1 |
| S6 | Web | Nghiên cứu Việt Nam tamsulosin sỏi niệu quản | Cần Thơ 2023; HMU; Duy Tân; Huế; thuvienso | Xem bảng 2 |
| S7 | Tái mở nguồn đã ghi ở hồ sơ dự án | EAU 2026; MEDLINE các PMID then chốt; PMC Cochrane/Sun/Hollingsworth; PDF VUNA 2015; tạp chí Cần Thơ; PDF Abdel-Meguid | — | Mở lại trước khi đưa vào bib |

## 2. Sàng lọc

| Ref ID | Nguồn | Năm | NN | Loại ADR-008 | Quyết định | Bib key | Xác minh |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | EAU Guidelines on Urolithiasis | 2026 | en | ky_thuat | include | eau2026urolithiasis | Đã mở Uroweb + PDF |
| R02 | VUNA hướng dẫn sỏi tiết niệu | 2015 | vi | kinh_dien | include | vuna2015soi | Đã mở PDF |
| R03 | Pickard, SUSPEND, Lancet | 2015 | en | kinh_dien | include | pickard2015suspend | MEDLINE PMID 25998582 |
| R04 | Furyk, Ann Emerg Med | 2016 | en | kinh_dien | include | furyk2016dust | MEDLINE PMID 26194935 |
| R05 | Ye, Eur Urol | 2018 | en | kinh_dien | include | ye2018tamsulosin | MEDLINE PMID 29137830 |
| R06 | Meltzer, JAMA Intern Med | 2018 | en | kinh_dien | include | meltzer2018tamsulosin | MEDLINE PMID 29913020 |
| R07 | Vincendeau, Arch Intern Med | 2010 | en | kinh_dien | include | vincendeau2010tamsulosin | MEDLINE PMID 21149761 |
| R08 | Abdel-Meguid, Can J Urol | 2010 | en | kinh_dien | include | abdelmeguid2010tamsulosin | PDF + MEDLINE PMID 20566010; DOI không thấy |
| R09 | Wang, Ann Emerg Med | 2017 | en | kinh_dien | include | wang2017tamsulosin | MEDLINE PMID 27616037 |
| R10 | Hollingsworth, BMJ | 2016 | en | kinh_dien | include | hollingsworth2016alpha | MEDLINE PMID 27908918 + PMC |
| R11 | Campschroer, Cochrane | 2018 | en | kinh_dien | include | campschroer2018alpha | MEDLINE PMID 29620795 + PMC |
| R12 | Cui, J Urol | 2019 | en | kinh_dien | include | cui2019tamsulosin | MEDLINE PMID 30694932 |
| R13 | Sun, Medicine | 2019 | en | kinh_dien | include | sun2019tamsulosin | MEDLINE PMID 30855496 + PMC; số người bệnh mâu thuẫn |
| R14 | Yang, Int J Clin Exp Pathol | 2026 | en | ky_thuat | include | yang2026tamsulosin | DOI + MEDLINE PMID 42466212 |
| R15 | Đặng Văn Thắng, Tạp chí Y Dược học Cần Thơ | 2023 | vi | ky_thuat | include | dang2023tamsulosin | Trang bài + toàn văn PDF |
| R16 | Bùi Văn Chiến, Y học thực hành | 2014 | vi | kinh_dien | pending | buichien2014tamsulosin | Danh mục Duy Tân; toàn văn chưa mở |
| R17 | Đàm Trung Kiên, luận văn HMU | 2020 | vi | ky_thuat | pending | damkien2020tamsulosin | Mục lục; PDF khóa |
| R18 | Trịnh Anh Tuấn, luận văn HMU | 2020 | vi | ky_thuat | pending | trinhtuan2020luanvan | Mục lục; kết cục tán sỏi sau thất bại |
| R19 | Trịnh Anh Tuấn, bài tạp chí | 2020 | vi | ky_thuat | pending | — | Chỉ mở bản trích thuvienso.net; trang nhà xuất bản `CHƯA XÁC MINH` |
| R20 | Lê Đình Khánh, CSDL Huế | 2016 | vi | kinh_dien | pending | — | Tên tạp chí trên trang: Tạp chí Trong nước; toàn văn chưa mở |
| R21 | Nguyễn Đức Cường, CSDL Huế | 2010 | vi | kinh_dien | exclude | — | Hỗ trợ sau tán sỏi ngoài cơ thể |
| R22 | Mai Hoàng Dương, luận văn BSNT Huế | 2017 | vi | kinh_dien | pending | — | Chỉ danh mục; toàn văn chưa mở |
| R23 | Khalid, BMC Urol silodosin vs tamsulosin | 2026 | en | ky_thuat | pending | — | PubMed PMID 43035721; chưa trích toàn văn vào bib |
| R24 | Hasan, Urol Int cetirizine + tamsulosin | 2026 | en | ky_thuat | pending | — | PMID 43109749 / 42900654 cùng DOI; chưa đọc toàn văn |
| R25 | Ilic, Healthcare Basel, trẻ em | 2026 | en | ky_thuat | exclude | — | Quần thể trẻ em |
| R26 | Park, Vet Sci, chó | 2026 | en | ky_thuat | exclude | — | Thú y |
| R27 | nckh.net tamsulosin + NSAID Huế | — | vi | — | pending | — | Mở trang hết thời gian chờ; `CHƯA XÁC MINH` |
| R28 | Nghiên cứu tamsulosin tại BV Đa khoa Đông Anh | — | vi | — | exclude | — | Không tìm thấy nguồn công khai |

## 3. Đếm tạm danh mục bib

- Tổng entry `library.bib`: 18
- Tiếng Việt: 5 (`vuna2015soi`, `dang2023tamsulosin`, `buichien2014tamsulosin`, `damkien2020tamsulosin`, `trinhtuan2020luanvan`) → 5/18 = 27,8%
- Phase B chưa đóng; tỷ lệ sẽ đếm lại khi chốt danh mục cuối.
