# External evidence and design boundary

Reviewed 04/12/2026. Public sources establish the surrounding iHanoi service; they do not certify this coursework module's proposed APIs, routing threshold, HPC clients or costs.

| Claim | Evidence | Treatment in this submission |
|---|---|---|
| iHanoi is a city citizen app with reporting and public information functions | [Hanoi decision 1207/QĐ-UBND](https://vanban.hanoi.gov.vn/van-ban/ve-viec-ban-hanh-quy-che-quan-ly-van-hanh-va-su-dung-ung-dung-cong-dan-thu-do-so-ihanoi-219322); [city summary](https://hanoi.gov.vn/chi-dao-cua-ubnd-thanh-pho-ha-noi/ban-hanh-quy-che-quan-ly-van-hanh-va-su-dung-ung-dung-cong-dan-thu-do-so-4250303111821861.htm) | Verified context only. |
| Citizens can sign in and submit online feedback with supporting details/media | [Hanoi public service guide](https://ttpvhcc.hanoi.gov.vn/video/cong-dan-co-the-gui-phan-anh-kien-nghi-truc-tuyen-tren-ung-dung-ihanoi-2850250627193036908.htm) | Supports the citizen reporting context, not the proposed Alert Module endpoints. |
| Local iHanoi operating rules can set review and processing responsibilities | [Hà Đông ward regulation](https://datafiles.hanoi.gov.vn/gov-hni/6985/VanBan/2025/10/23/2.%20QD%20QUY%20CH%E1%BA%BE%20QU%E1%BA%A2N%20L%C3%9D-%20V%E1%BA%ACN%20H%C3%80NH%20IHANOI.pdf) | Local example only; its deadlines are not applied citywide or substituted for the team's SLA scenario. |
| The 0.90 AI threshold, 26-hour LGSP freshness, OC-01/02 APIs and HPC client integrations | [Design baseline](../architecture/design-baseline.md), [operational contracts](../architecture/operational-closures.md) | Team design decisions and integration dependencies. No public source above verifies that these are deployed iHanoi capabilities. |
| 2,000 reports/year, labour factors and financial case | [Assumptions](assumptions.md), [W6](../function-list/w6-cash-flow.md), workbook `Sources` | Course scenario inputs; do not present them as observed module demand. |

The public [2025 AI hotline decision](https://vanban.hanoi.gov.vn/chi-tiet-van-ban/ve-viec-van-hanh-tong-dai-thong-minh-ai-ho-tro-tra-loi-tu-dong-cho-nen-tang-ung-dung-ihanoi-va-he-t-228486) covers a separate service; it is not evidence that the proposed incident classifier already exists.
