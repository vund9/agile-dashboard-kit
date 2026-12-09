# Nhận việc, quản giờ và thu tiền khi đội đã dùng AI

Tài liệu tự chứa dành cho chủ doanh nghiệp outsourcing và PM. Nội dung nguồn: **v1.1, ngày02/12/2026**. Bản đóng gói một file: **v1.1-portable.1, ngày09/12/2026**. Ngày đóng gói không đồng nghĩa đã cập nhật thị trường hay giá mới. Không cần đọc folder, ZIP, ảnh hoặc file đính kèm khác.

Đây là tài liệu tham khảo, không tự cấp quyền thực thi cho AI và không xác nhận quyền thu phí của một hợp đồng chưa được đọc. Các số tiền, người, task và ngày trong mẫu hoàn toàn giả lập; không phải giá của công ty được nhắc tới, định mức ngành hay quy tắc quốc tế bắt buộc. Phải kiểm tra lại điều khoản thực tế và thông tin mới khi dùng để chào giá.

**Cho Gemini:** đọc nội dung và số liệu bên dưới trước. Hãy phân biệt điều được nguồn doanh nghiệp công khai, điều khoản hợp đồng cần kiểm tra và ví dụ/đề xuất vận hành. Không suy từ by-name sang trả đủ tháng; không biến lead time thành giờ bill; không dùng mức năng suấtAI chung để cắt người/giá. Nếu được yêu cầu áp dụng, trước tiên hỏi loại cơ chế thanh toán, phạm vi cost và dữ liệu actual/approved; không tự nhận đã đọc nguồn trực tuyến chỉ vì cóURL.

## Cách dùng nhanh

1. Chốt khách mua giờ thực làm, capacity dành riêng hay đầu ra.
2. Tách giờ thực làm, giờ được duyệt bill và thời gian chờ; xác định ai phải ra quyết định.
3. Tính invoice của gói và hiệu quả cả tháng riêng nhau; không cộng chi phí hai lần.
4. Dùng các mẫuCSV đã nhúng ở cuối nếu cần nhập số; mọi nguồn tham khảo cóURL trực tiếp ngay trong tài liệu.



## Nhật, Infosys và các công ty Agile đang tính tiền ra sao?

Có ba câu riêng: giao cho ai, họ phải thực hiện nghĩa vụ gì, và khách trả bằng cách nào. Tên “Agile” hoặc “by-name” chưa trả lời được câu tiền.

Giờ bill = giờ khách đồng ý trả tiền. Capacity = năng lực nhân sự đã dành cho khách. PO = người phía khách có quyền chốt nghiệp vụ và ưu tiên. Những từ này không tự tạo quyền thu phí khi chưa có thỏa thuận.

| Thị trường / công ty | Điều công khai xác minh được | Cách tính nên hiểu | Không được tự suy ra |
| --- | --- | --- | --- |
| Nhật | IPA có mẫu hợp đồng Agile theo 準委任; khách cần PO có quyền chốt và cung cấp quyết định. Sun* công khai cung ứng đội lab linh hoạt. | 人月 là nhân-tháng: dùng làm đơn vị effort/capacity. Hóa đơn có thể theo phần capacity tháng đã mua hoặc quy đổi giờ đủ điều kiện, tùy deal. | Không có quy tắc toàn Nhật luôn160h/tháng, luôn bill mọi giờ chờ hoặc 準委任 luôn trả theo giờ. |
| Ấn Độ — Infosys | Có T&M, unit-of-work và fixed-price. Theo dõi nhân-tháng được bill / nhân-tháng sẵn có. Khách đang đòi chia sẻ lợi ích AI trong giá. | Với T&M: đối soát effort và rate theo hợp đồng. Với đầu ra cố định: estimate và giá gói là cơ chế khác. Quản cả phần năng lực chưa bán được. | Không có rate AI chung, tỷ lệ giảm giá chung hoặc bằng chứng rằng mọi deal by-name đều trả đủ tháng. |
| Axon Active | Mô tả đội dedicated lâu dài, có tên, làm theo Scrum; mô hình này có chi phí tháng dễ dự đoán. Khách định hướng và ưu tiên sản phẩm. | Học cách bán và giữ một đội ổn định, đồng thời ghi rõ khách mua availability hay actual hours trong proposal. | Chưa có rate card hoặc quy tắc tiền chờ công khai đủ để kết luận invoice của mọi khách Axon. |
| Netguru — ví dụ Agile khác | Mô tả dedicated team làm sprint theo T&M; khuyên dùng T&M khi sản phẩm còn thay đổi, fixed-scope khi phạm vi đã rõ. | Sprint giúp chọn và kiểm tra việc; invoice theo cơ chế đã ký. Estimate của Sprint không tự là số giờ được thu. | Không phải công ty Agile nào cũng bán một Sprint trọn gói hoặc tính giá theo story points. |
| 10KB — ví dụ invoice rõ | Công bố mặc định T&M, invoice cuối tháng theo giờ thực làm; báo giờ gắn với ticket/ngữ cảnh có thể truy vết. | Mỗi tuần ghi và duyệt giờ theo công việc, cuối tháng đối soát hóa đơn. Phí dịch vụ ngoài xử lý theo thỏa thuận. | Đây là cơ chế của10KB, không suy ra mọi công ty Agile hoặc Axon đều dùng đúng cách này. |

**Nguồn:** IPA — mẫu hợp đồng Agile Nhật — https://www.ipa.go.jp/digital/model/agile20200331.html; Sun* — lab development — https://sun-asterisk.com/service/development/lab_development/; Infosys FY2026 — https://www.sec.gov/Archives/edgar/data/1067491/000119312526270520/infy-20260331.htm; Axon Active — so sánh mô hình cung ứng đội — https://axonactive.com/blog/dedicated-team-vs-staff-augmentation/; Netguru — web development — https://www.netguru.com/services/web-application-development-services; 10KB — cách lập hóa đơn — https://10kb.nl/en/methods/agreements-and-guarantees/rates-and-invoicing.

### Ba điểm cần hiểu đúng, không cần học thuộc thuật ngữ

**Nhật:** 請負 hướng tới nghĩa vụ hoàn thành công việc; 準委任 hướng tới thực hiện nghiệp vụ theo nghĩa vụ chuyên môn đã thỏa thuận. 準委任 vẫn có cách trả theo thực hiện hoặc gắn với bàn giao thành quả, không đồng nghĩa “trả giờ và không có đầu ra”. Đó là loại nghĩa vụ; 人月 là đơn vị đo. JPO IP BASE giải thích — https://ipbase.go.jp/learn/point/ai/page05.php. Phải xem điều khoản của deal cụ thể.

**Infosys:** trong earnings call23/10/2026, lãnh đạo nói khách yêu cầu được hưởng productivity AI và một số yêu cầu giá vượt mức lợi ích kinh tế họ chấp nhận. Bài học là đàm phán mức tiết kiệm có thể thực hiện và bảo vệ hiệu quả kinh tế, không hứa mọi kỳ vọng AI. Transcript chính thức — https://www.sec.gov/Archives/edgar/data/1067491/000106749126000044/exv99w05.htm.

**Axon:** tổ chức đội ổn định giúp giữ hiểu biết sản phẩm. “Chi phí tháng dễ dự đoán” trong bài mô tả không thay thế SOW/điều khoản actual hours, availability, nghỉ, notice và tiền chờ của một khách cụ thể.

### Vậy một đội Agile tính T&M thế nào?

**Ví dụ giả lập, không phải giá của các công ty trên:** hai người có thể dành10 ngày ×8h/ngày cho Sprint ⇒160h capacity. Sau Sprint, có140h đủ điều kiện được duyệt.

| Nếu hợp đồng đã ký là... | Khoản tính phí trong ví dụ | 20h còn lại xử lý thế nào? |
| --- | --- | --- |
| Actual-hours T&M,40USD/h | 140h ×40 = 5.600USD . | Xem nguyên nhân, việc thay thế và standby rule. Không tự biến160h kế hoạch thành160h invoice. |
| Giữ riêng capacity của cả Sprint, phí đã chốt6.400USD | 6.400USD trước điều chỉnh , chỉ khi đáp ứng availability và điều kiện hợp đồng. | Khách đã mua capacity; hai bên dùng backlog khác được duyệt hoặc xử lý chờ/credit theo cam kết. Không tự giảm phí chỉ vì task ít giờ hơn. |

PO chọn ưu tiên; team forecast phần có thể hoàn thành, gồm review/test và phụ thuộc. Số story points hoặc số task Done dùng để theo dõi giao hàng, không tự thay giờ thực tế hoặc phí capacity trên hóa đơn. Làm nhiều Sprint cũng không tự bảo đảm business outcome.

**Áp dụng cho công ty của bro:** bán một đội có lịch và kỹ năng rõ; công khai actual hours/đầu ra; quy định trách nhiệm PO và giờ chờ; đo thử AI trước khi chia lợi ích lúc báo giá/gia hạn. Giữ backlog sẵn sàng để người không ngồi chờ một quyết định duy nhất.

## 1. Chốt đúng thứ khách đang mua

“By-name” là giao đúng người có tên trong hợp đồng. Chỉ từ chữ đó, chưa biết thời gian chờ có được trả tiền hay không.

| Cách khách trả tiền | Hiểu đơn giản | AI làm nhanh hơn thì sao? |
| --- | --- | --- |
| Giờ làm thực tế | Khách trả các giờ người thực làm, đủ điều kiện và được duyệt. Cần đọc quy tắc meeting, review, sửa lỗi và standby. | Cùng việc có thể bill ít giờ hơn. Phần giờ được giải phóng cần dùng cho việc có giá trị khác hoặc bán thêm việc. |
| Giữ riêng người / năng lực theo kỳ | Khách mua sự sẵn sàng theo lịch, kỹ năng và mức phân bổ đã chốt. Không chỉ mua giờ gõ code. | Giữ người sẵn sàng đúng cam kết; thống nhất dùng giờ dư cho backlog nào. Phí kỳ không tự giảm theo từng task nhanh hơn. |
| Trọn gói một đầu ra | Ví dụ một chức năng đã kiểm thử, triển khai và được nghiệm thu, với phạm vi rõ. | Supplier có thể hưởng lợi khi làm nhanh, đồng thời chịu rủi ro dự toán và làm lại theo hợp đồng. |

**Các công ty đang chuyển dần:** vẫn giữ T&M ở phần bất định; ở phần đo và giao được rõ hơn thì dùng thêm giá theo đầu ra, giao dịch hoặc kết quả. Các cách này cùng tồn tại. Infosys đã công bố sử dụng output/outcome và transaction-based trong một số trường hợp; không có cơ sở nói toàn ngành đã bỏ bán nhân lực. Nguồn: Infosys FY2026 — https://www.sec.gov/Archives/edgar/data/1067491/000119312526270520/infy-20260331.htm.

**Hành động đầu tiên của chủ công ty:** mở điều khoản payment của từng khách. Ghi lại: mua giờ thực làm hay giữ riêng capacity, có tối thiểu cam kết không, chờ khách tính thế nào, ai được điều chuyển người. Chưa rõ thì chốt bằng văn bản trước khi tiếp tục dựa vào khoản tiền đó.

## 2. Task chờ năm ngày: ai chịu thiệt?

Ví dụ giả lập: một người nhận task, từ lúc bắt đầu đến xong trôi qua **năm ngày làm việc × 8 giờ = 40 giờ theo lịch**. Để dễ hiểu, ví dụ này không có nhiều người làm song song.

14h xử lý18h chờ khách8h chờ vendor

14h xử lý gồm phân tích, trao đổi thực sự, code và kiểm thử. 18h chờ tài liệu/quyết định của khách. 8h còn lại chờ nội bộ vendor. **40h là thời gian trôi qua; chưa phải 40h được tính tiền.** Với nhiều người hoặc xử lý song song, phải dùng timesheet để biết tổng giờ-người, không cộng từ thanh thời gian này.

| Hợp đồng | Khoản nào có thể thu? | Ai đang chịu thiệt? |
| --- | --- | --- |
| Trả giờ thực làm | Trong ví dụ, tối đa phần 14h đủ điều kiện được duyệt; standby chỉ thu nếu đã thỏa thuận. Chờ khách 18h không tự biến thành giờ bill. | Vendor trả lương cho giờ nhàn rỗi chưa bán được; khách chịu chậm tiến độ/mất cơ hội. Không phải chỉ một bên thiệt. |
| Giữ riêng capacity | Phí capacity theo kỳ có thể vẫn được trả khi chờ khách, nếu vendor đáp ứng availability đã cam kết. Kiểm tra quyền điều chuyển, SLA và credit. | Khách có thể trả phí mà nhận ít đầu ra; vendor vẫn có nghĩa vụ giữ đúng người/năng lực. Lỗi nội bộ có thể phát sinh trách nhiệm theo hợp đồng. |

**“Ai gây chờ” và “ai có nghĩa vụ trả tiền chờ” là hai câu khác nhau.** Nguyên nhân chờ cần bằng chứng; quyền thu phí, credit hay bồi hoàn cần điều khoản hợp đồng. PM không tự thêm giờ chờ vào timesheet hoặc tự miễn trừ trách nhiệm.

### Thử tính riêng ví dụ chờ này

| Tham số giả lập | Giá trị mặc định |
| --- | --- |
| Cách trả tiền | Giờ thực làm |
| Giờ xử lý đủ điều kiện được duyệt | 14 |
| Đơn giá giờ (USD) | 40 |
| Standby được duyệt riêng (USD) | 0 |
| Phí capacity đã ký cho kỳ (USD) | 1600 |
| Credit theo thỏa thuận (USD) | 0 |

**Availability của ví dụ: chưa xác minh.** Chưa xác nhận vendor đáp ứng availability cam kết của kỳ này.

**Tính rõ hai cơ chế riêng từ số mặc định:**

- Actual-hours: 14 giờ đủ điều kiện × 40 USD/giờ + 0 USD standby riêng − 0 USD credit = **560 USD**. Đây không phải40 giờ invoice.
- Reserved capacity: phí kỳ đã ký1.600 USD − credit được duyệt0 USD = **1.600 USD chỉ khi đã xác minh đáp ứng availability và điều kiện hợp đồng**. Mặc định checkbox xác minh chưa được chọn, nên chưa được kết luận đủ điều kiện thu phí này.
- Credit không tự đặt; nếu credit lớn hơn giá trị phí/giờ của kỳ thì phải đối soát riêng, không tự chốt số âm. Không suy ra phí capacity từ số giờ task chờ. Các số là giả lập. Không cộng phí actual-hours và phí capacity như hai hóa đơn cho cùng nghĩa vụ.

Các số giả lập; không lấy số giờ task bị chờ để tự suy ra phí giữ người. Credit nhập theo điều khoản được duyệt, không tự đặt.

## 3. Ai phải lên tiếng, và nói gì?

| Người | Việc cần làm |
| --- | --- |
| Developer / người thực hiện | Báo ngay thiếu gì, đã hỏi từ lúc nào, phần nào bị chặn, phần nào vẫn làm được. Ghi giờ xử lý và trạng thái chờ riêng. |
| Lead / PM | Xác minh blocker; báo tác động đến ngày giao/capacity; đưa phương án làm phần khác, đổi ưu tiên hoặc dời lịch. Theo dõi tới khi có quyết định. |
| PO / đầu mối có quyền quyết định của khách | Chốt nghiệp vụ, cung cấp đầu vào, duyệt ưu tiên và thời điểm phản hồi. Không để câu hỏi đi vòng giữa những người không có quyền chốt. |
| Account manager / chủ doanh nghiệp | Chốt thay đổi thương mại nếu cần: standby, mức giữ người, giảm/tăng capacity, lịch release người hoặc thay đổi phạm vi. Giữ bằng chứng chấp thuận. |

**Mẫu PM gửi khách — ví dụ minh họa:**

> Task A đang thiếu quyết định X; chúng tôi đã gửi câu hỏi lúc 10:00 hôm nay. Phần Y bị chặn, còn phần Z có thể làm tiếp. Nếu chưa nhận quyết định trước mốc hai bên chốt, ngày giao sẽ cần cập nhật.
> 
> Đề xuất: chuyển An sang task B trong thời gian chờ, theo quyền điều phối đã thỏa thuận. Anh/chị xác nhận giúp người chốt X, hạn phản hồi và phương án ưu tiên. Khoản chờ có tính phí hay không sẽ xử lý theo điều khoản hiện hành; nếu cần đổi, hai bên xác nhận trước.

**Trong thời AI, các điểm cũ phải đổi như sau:**

| Điểm vướng | Đổi cách vận hành | Bằng chứng cần nhìn |
| --- | --- | --- |
| “Đang làm tài liệu” | AI hỗ trợ bản nháp; người rà lại. Tài liệu tập trung quyết định và tiêu chí nghiệm thu, đúng mức cần thiết. | Câu hỏi nào còn mở, ai chốt, ảnh hưởng phần việc nào. |
| “Đang communicate” | Gom câu hỏi, đề xuất lựa chọn, ghi lại quyết định. Thỏa thuận nhịp phản hồi và người có quyền chốt. | Giờ trao đổi thực; câu hỏi đã giải quyết; thời gian chờ riêng. |
| “Do quy trình” | Chỉ rõ cổng nào tắc: quyền truy cập, review, QA hay duyệt nghiệp vụ. Sửa cả khâu nội bộ vendor. | Thời điểm bị chặn, owner, hạn phản hồi và ngày giao bị ảnh hưởng. |
| “AI code nhanh rồi” | Lập kế hoạch cả review/test/triển khai và chờ xác nhận; phân lại kỹ năng khi khâu kiểm tra bị nghẽn. | Từ nhận việc đến nghiệm thu nhanh hơn bao nhiêu, không chỉ giờ viết code. |

AI không quyết định nghiệp vụ thay khách và không tự rút SLA phản hồi của khách. Hai bên cần thống nhất lại nhịp làm việc. Vendor chịu trách nhiệm về câu hỏi rõ, cảnh báo sớm và chậm trễ thuộc mình; khách chịu quyết định/đầu vào thuộc mình.

## 4. Một gói việc: dự toán → giờ thực → hóa đơn

Ví dụ giả lập một chức năng nhập đơn hàng. **Mọi giờ dưới đây là giờ người, đã tính cách dùng AI.** Số không phải định mức ngành; thay bằng dữ liệu các gói tương tự của chính công ty.

Chốt đầu ra→ Dự toán giờ người→ Kiểm tra đúng kỹ năng→ Ghi giờ thực→ Duyệt giờ bill→ Xuất hóa đơn

Bản một file này ghi rõ số mặc định và phép tính; không chạy calculator. Có thể thay số để tự tính hoặc nhờ Gemini giải thích từng bước. Mẫu dữ liệu đã nhúng trong các phụ lục bên dưới.

| Tham số giả lập | Giá trị mặc định |
| --- | --- |
| Đơn giá khách trả / giờ (USD) | 40 |
| Trần giờ bill đã được cho phép | 80 |
| Chi phí phân bổ / giờ người (USD) | 20 |
| Chi phí AI cho gói này (USD) | 100 |

| Hạng mục | Giờ dự toán | Giờ thực người đã làm | Giờ đủ điều kiện, được duyệt bill |
| --- | --- | --- | --- |
| Làm rõ yêu cầu | 10 | 10 | 10 |
| Lập trình có AI | 25 | 30 | 30 |
| Review, kiểm thử, sửa lỗi dự kiến | 25 | 25 | 25 |
| Triển khai, bàn giao | 10 | 10 | 10 |
| Đào tạo nội bộ trong ví dụ | 0 | 5 | 0 |

**Kết quả tính từ số mặc định trên:**

| Chỉ tiêu | Cách tính | Kết quả |
| --- | --- | --- |
| Tổng dự toán | 10 + 25 + 25 + 10 + 0 | 70 giờ-người |
| Tổng thực làm | 10 + 30 + 25 + 10 + 5 | 80 giờ-người |
| Tổng giờ đủ điều kiện được duyệt bill | 10 + 30 + 25 + 10 + 0 | 75 giờ-người |
| Invoice mô phỏng | 75 × 40 | 3.000 USD |
| Chi phí gói theo phân bổ | 80 × 20 + 100 | 1.700 USD |
| Lãi gói theo phân bổ | 3.000 − 1.700 | 1.300 USD |

75 giờ bill không vượt cap80 giờ. Đây là tính toán theo giả định đã duyệt, không thay phê duyệt của khách. Nếu giờ bill vượt cap thì chưa được chốt invoice/lãi theo số đó: cần phê duyệt tăng cap hoặc xử lý phần chưa được chấp nhận; không tự cắt hay hợp thức hóa giờ vượt.

Tiền thu khách = giờ đủ điều kiện được duyệt × đơn giá đã ký.

70h dự toán dùng để bố trí người và báo kỳ vọng. 80h là trần được phép, không phải số giờ đã bán chắc chắn. Đội thực làm80h nhưng5h đào tạo nội bộ trong ví dụ không bill ⇒75h tính tiền. AI100USD đã nằm trong đơn giá của ví dụ nên không cộng thêm vào invoice.

Lãi của gói việc là số theo **chi phí phân bổ**. Chi phí/giờ phải rõ đã gồm lương và chi phí chung nào; không cộng trùng. Tháng vẫn phải trả nguyên lương thì cần tính riêng ở mục5. Meeting, review và sửa lỗi có bill hay không theo hợp đồng; ví dụ này giả định75h đã đủ điều kiện.

PO/SM và các cuộc họp có thể tính giờ riêng, đã gồm trong đơn giá/phí đội hoặc do vendor chịu; không tự thêm lần nữa. Một người giám sát hai lượt AI cùng lúc không tự tạo hai giờ người trong một giờ đồng hồ. Timesheet ghi hoạt động thực và không ghi trùng cho hai task/khách.

**Kiểm tra người trước khi hứa ngày:** tổng70h không bảo đảm giao kịp nếu25h review/test chưa có người rảnh. Lead phải kiểm từng kỹ năng, lịch nghỉ, việc đang làm và phụ thuộc khách. Trong Sprint, ưu tiên tháo việc gần hoàn tất trước khi kéo thêm code mới.

Trong vận hành thật, ghi timesheet theo ngày, người và task; bảng trên chỉ tổng hợp một gói. Timesheet mẫu và bảng blocker đã được nhúng đầy đủ ở phụ lục, không cần ZIP hoặc file bên ngoài.

## 5. Chủ công ty: tháng này có đủ tiền trả đội không?

Một phép tính độc lập cho **toàn tháng theo giờ thực làm**, không cộng lặp chi phí gói việc ở mục4 vào đây. Giả định các khoản chi phí tháng đã nhập được giữ nguyên trong kỳ, kể cả khi ít giờ được bill. Không dùng phép tính giờ hòa vốn này thay cách thu phí cố định của đội.

| Tham số giả lập | Giá trị mặc định |
| --- | --- |
| Lương và chi phí nhân sự / tháng (USD) | 9000 |
| Chi phí khác, chưa nằm trong lương (USD) | 3000 |
| Toàn bộ AI / tháng (USD) | 1000 |
| Đơn giá bình quân / giờ (USD) | 40 |
| Giờ đủ điều kiện đã được khách duyệt tháng này | 350 |
| Giờ tối đa có thể dành cho khách tháng này | 400 |
| Mức lãi muốn đạt trong tháng (USD) | 1000 |

**Kết quả tháng từ số mặc định trên:**

| Chỉ tiêu | Cách tính | Kết quả |
| --- | --- | --- |
| 1. Tổng chi phí tháng phải gánh | 9.000 + 3.000 + 1.000 | 13.000 USD |
| 2. Giờ bill cần để hòa vốn | 13.000 ÷ 40 | 325 giờ |
| 3. Giờ bill đã được duyệt | Dữ liệu giả lập đầu vào | 350 giờ |
| Doanh thu mô phỏng | 350 × 40 | 14.000 USD |
| Thặng dư theo phạm vi chi phí nhập | 14.000 − 13.000 | 1.000 USD |
| Giờ bill cần để đạt lãi mục tiêu | (13.000 + 1.000) ÷ 40 | 350 giờ |

Capacity400 giờ là giới hạn để kiểm tra tính khả thi, không phải giờ tự động được trả tiền. Nếu giờ hòa vốn lớn hơn capacity, cần đổi giá/chi phí/phạm vi/năng lực; không thể chỉ yêu cầu team bận hơn. Nếu nhập bill vượt capacity, phải sửa dữ liệu/phân bổ trước khi kết luận. Đây là phép tính cả tháng riêng, không cộng chi phí gói việc ở mục4 thêm lần nữa.

Giờ cần bán để hòa vốn = tổng chi phí tháng ÷ đơn giá bình quân.

Chỉ đưa vào tổng chi phí những khoản chưa bị tính trùng. Nếu AI/API hoặc chi phí khác tăng theo mỗi giờ bill, phép tính cần đổi thành: chi phí cố định ÷ (đơn giá − chi phí tăng thêm/giờ), và không đưa khoản tăng thêm đó vào chi phí cố định lần nữa. Công cụ đơn giản này chưa mô phỏng sự tăng đó. Kết quả trước thuế và các khoản chưa được tính; invoice chưa đồng nghĩa đã thu được tiền. Theo dõi nợ khách/dòng tiền riêng.

**Nếu thiếu giờ bán:** mở thêm backlog của khách hiện tại theo ưu tiên đã duyệt; bán năng lực dư cho khách khác theo quyền điều phối; hoặc điều chỉnh capacity/chi phí theo thỏa thuận. Không kéo dài task hay tạo thêm tài liệu để đủ giờ.

## 6. Việc chủ công ty làm ngay

- **Với mỗi khách:** viết một dòng xác định họ mua giờ thực làm hay capacity. Chốt quy tắc bill, chờ và điều chuyển.

- **Với mỗi task:** lead có estimate giờ người khi dùng AI, tiêu chí nghiệm thu, người chốt phía khách và phụ thuộc còn mở.

- **Khi bị chặn:** developer ghi log; PM gửi tác động và phương án; khách chốt ưu tiên; AM/chủ doanh nghiệp chốt thay đổi phí nếu cần.

- **Mỗi tuần:** duyệt giờ theo người/task, xem chờ khách và chờ nội bộ riêng; kiểm estimate còn lại, trần phí và ngày giao.

- **Mỗi tháng:** xem tổng chi, giờ cần bán và giờ được khách trả. Giữ cuộc trao đổi với khách bằng đầu ra/chất lượng/thời gian tới nghiệm thu.

Giữ khách bằng giao việc rõ và ít thời gian bị kẹt. Giữ lợi nhuận bằng bán đủ năng lực có ích và thu đúng giờ/cam kết đã ký.

### Nguồn và giới hạn

Các bảng số, quy trình và mẫu thông báo ở đây là đề xuất giả lập, không phải định mức quốc tế hay điều khoản pháp lý áp tự động. Không kết luận quyền thu phí của một hợp đồng cụ thể khi chưa đọc hợp đồng đó.

- FAR52.232-7 — https://www.acquisition.gov/far/52.232-7: ví dụ chính thức của mua sắm liên bang Mỹ về tính khoản thanh toán từ giờ lao động thực hiện và yêu cầu chứng từ. Không áp mặc định cho mọi T&M.

- UK Risk Allocation and Pricing Approaches — https://www.gov.uk/government/publications/the-sourcing-and-consultancy-playbooks/risk-allocation-and-pricing-approaches-guidance-note-html: cơ chế trả tiền và bên chịu rủi ro cần thiết kế cùng nhau; cần nêu dependency của khách.

- DORA,10/03/2026 — https://dora.dev/insights/balancing-ai-tensions/: thời gian tiết kiệm ở generation có thể chuyển sang verification; không dùng như hệ số năng suất cho mọi team.

- Infosys FY2026 — https://www.sec.gov/Archives/edgar/data/1067491/000119312526270520/infy-20260331.htm: bằng chứng doanh nghiệp dùng thêm nhiều mô hình thương mại; không chứng minh mọi công ty đã chuyển giống nhau.

Nguồn được kiểm chứng trong bản gốc ngày02/12/2026. Nội dung1.1 thay bản1.0 làm hướng dẫn chính. Đóng gói một file ngày09/12/2026 không phải lần nghiên cứu/xác minh nguồn mới. Mọi đầu vào tiền trong ví dụ phải cùng currency.



## Quy tắc kiểm tra số và giới hạn của ví dụ

- Giờ, tiền và rate phải hữu hạn, không âm; rate dùng phép chia phải lớn hơn0. Ô trống không mặc định là0.
- Với bảng actual-hours, giờ bill từng dòng không được lớn hơn giờ thực làm của dòng đó; standby nếu có phải tách và căn cứ thỏa thuận riêng. Phí reserved capacity là cơ chế riêng, không biến thành giờ người đã làm.
- Cap80 giờ là trần đã được cho phép, không phải minimum commitment80giờ. Không tự thêm10giờ dự phòng vào hóa đơn. Nếu vượtcap, cần phê duyệt thay đổi hoặc giải quyết phần chưa được chấp nhận trước khi chốt.
- Chi phí1.700USD và lãi1.300USD là economics theo phân bổ của một gói; không chứng minh payroll/cash của cả doanh nghiệp đã giảm. Lương còn phải trả khi ít giờbill nên xem riêng tổng chi tháng.
- Công thức hòa vốn trong ví dụ là `H_be = F / r`, với toàn bộ13.000USD được giả định cố định trong kỳ vàr=40USD/giờ. Nếu có cost biến đổivUSD/giờbill: `H_be = F / (r − v)`, chỉ dùng khir>v; không đồng thời đưa cùng cost biến đổi vàoF. Với mục tiêu lãiT: `H_target = (F + T) / (r − v)`. Đơn vị kết quả làgiờbill/tháng. Đây là suy ra số học của ví dụ, không công thức giáISO.
- Thời gian trôi qua và giờ-người khác nhau khi nhiều người/song song. Một giờ đồng hồ giám sát nhiều agent không tạo nhiều giờ người hoặc cho phép bill trùng hai khách.
- Revenue/invoice chưa bằng tiền đã thu: theo dõi công nợ, dòng tiền, thuế và các khoản chưa đưa vào cost riêng.

## Phụ lục: bốn mẫuCSV đầy đủ trong một file

Các mẫu giữ nguyên giá trị của bộ nguồn1.1. Ngày ở timesheet là ngày giả lập, không phải lịch sử làm việc thực tế hoặc lần cập nhật nguồn. Có thể sao chép từng khốiCSV nếu muốn dùng bảng tính; các khối đã nằm ngay đây, không cần mở file khác. CSV chỉ là dữ liệu mẫu, không chứa công thức tự tính.

### Mau-goi-viec.csv

```csv
Hang muc,Gio du toan,Gio thuc,Gio duyet bill
Lam ro,10,10,10
Lap trinh co AI,25,30,30
Review test,25,25,25
Trien khai,10,10,10
Dao tao noi bo,0,5,0
```

### Mau-timesheet.csv

```csv
Ngay gia lap,Nguoi gia lap,Task,Noi dung,Gio thuc,Gio bill duyet,Ghi chu
2026-12-07,An,A,Lam ro,6,6,Demo da duyet
2026-12-08,An,A,Lam ro,4,4,Demo da duyet
2026-12-08,An,A,Lap trinh,4,4,Demo da duyet
2026-12-09,An,A,Lap trinh,8,8,Demo da duyet
2026-12-10,An,A,Lap trinh,8,8,Demo da duyet
2026-12-11,An,A,Lap trinh,8,8,Demo da duyet
2026-12-14,An,A,Lap trinh,2,2,Demo da duyet
2026-12-14,An,A,Trien khai,6,6,Demo da duyet
2026-12-15,An,A,Trien khai,4,4,Demo da duyet
2026-12-10,Binh,A,Review test,8,8,Demo da duyet
2026-12-11,Binh,A,Review test,8,8,Demo da duyet
2026-12-14,Binh,A,Review test,8,8,Demo da duyet
2026-12-15,Binh,A,Review test,1,1,Demo da duyet
2026-12-15,Binh,A,Dao tao noi bo,5,0,Demo khong bill
```

### Mau-blocker.csv

```csv
Task,Thieu/quyet dinh gi,Ben can hanh dong,Gui luc,Han phan hoi da chot,Anh huong ngay giao,Viec khac co the lam,PM phu trach,Quyet dinh da duoc duyet,Cach xu ly phi theo hop dong
A,Chot quy tac X,PO khach,Dien thoi diem,Dien moc da thong nhat,Dien ngay du kien,Task B neu duoc phep,Dien ten,Cho xac nhan,Khong tu dong bill gio cho
```

### Mau-chi-phi-thang.csv

```csv
Chi tieu gia lap,USD hoac gio
Luong va chi phi nhan su,9000
Chi phi khac chua included,3000
AI thang,1000
Don gia USD/h,40
Gio bill da duyet,350
Capacity gio,400
Lai muc tieu USD,1000
```

## Dấu vết nguồn đóng gói

- Nguồn nội dung được duyệt: tài liệu `AI-Delivery-Economics-v1.html`, nội dung1.1 ngày02/12/2026; tênfilev1 được giữ từ lần phát hành trước. Bản học thuật1.0 không phải nguồn của bản này.
- Giữ toàn bộ các mục hướng dẫn owner, bảng thị trường, ví dụ, mẫu thông báo, nguồn và giới hạn; chuyển các giá trị calculator mặc định cùng kết quả thành bảngtext rõ ràng; nhúng bốnCSV. Không thêm ratecard, giá thị trường hay kết quả nghiên cứu mới.
- NguồnHTML vàCSV gốc không bị thay đổi. Bản mộtfile này không cần các nguồn gốc bên ngoài để đọc hoặc hiểu số mẫu;URL tham khảo chỉ cần mạng nếu muốn kiểm chứng lại.
- SHA-256 nguồnHTML: `6dcaf9469f2168a5526001a234ff63b947c00bcf7f0708b996d80b5abd36ad49`.
