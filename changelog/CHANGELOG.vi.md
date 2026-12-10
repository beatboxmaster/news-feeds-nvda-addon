# Nhật ký thay đổi

## 2.1.0

### Mới

- Tiện ích đã được dịch sang thêm 56 ngôn ngữ, để người dân ở các quốc gia mà tiện ích bao quát có thể dùng bằng ngôn ngữ của mình: Tiếng Ả Rập, Tiếng Afrikaans, Tiếng Albania, Tiếng Amharic, Tiếng Ba Lan, Tiếng Ba Tư, Tiếng Bangla, Tiếng Bồ Đào Nha (Bồ Đào Nha), Tiếng Bồ Đào Nha (Brazil), Tiếng Bulgaria, Tiếng Catalan, Tiếng Croatia, Tiếng Do Thái, Tiếng Đan Mạch, Tiếng Đức, Tiếng Estonia, Tiếng Georgia, Tiếng Hà Lan, Tiếng Hàn, Tiếng Hindi, Tiếng Hungary, Tiếng Hy Lạp, Tiếng Iceland, Tiếng Ireland, Tiếng Italy, Tiếng Kazakh, Tiếng Kyrgyz, Tiếng Latvia, Tiếng Litva, Tiếng Mã Lai, Tiếng Macedonia, Tiếng Miến Điện, Tiếng Mông Cổ, Tiếng Na Uy (Bokmål), Tiếng Nepal, Tiếng Nga, Tiếng Nhật, Tiếng Pháp, Tiếng Phần Lan, Tiếng Romania, Tiếng Séc, Tiếng Serbia, Tiếng Slovak, Tiếng Slovenia, Tiếng Somali, Tiếng Tamil, Tiếng Tây Ban Nha, Tiếng Thái, Tiếng Thổ Nhĩ Kỳ, Tiếng Thụy Điển, Tiếng Trung (Giản thể), Tiếng Trung (Phồn thể, Đài Loan), Tiếng Trung (Phồn thể, Hồng Kông), Tiếng Ukraina, Tiếng Urdu, Tiếng Việt. Tiếng Indonesia vẫn được hỗ trợ.
- Tên quốc gia trong cài đặt Quốc gia, và trong nguồn Google News của mỗi quốc gia, được hiển thị bằng ngôn ngữ của bạn và sắp xếp theo thứ tự chữ cái của ngôn ngữ đó. Các tên này lấy từ dữ liệu Unicode CLDR trong Windows.
- Danh sách quốc gia tuân theo quy tắc chữ cái của ngôn ngữ NVDA, dùng thứ tự sắp xếp có sẵn trong Windows, nên các chữ có dấu và chữ đặc biệt khác nằm đúng chỗ bạn mong đợi.
- Tài liệu hướng dẫn của tiện ích đã được dịch sang cả 57 ngôn ngữ.

### Dành cho người dịch

- Tên quốc gia giờ là một phần của mẫu dịch (`locale-src/nvda.pot`), cùng với các chuỗi giao diện.
- `tools/locales.py init` biết quy tắc số nhiều của tất cả các ngôn ngữ trên.

## 2.0.0

- Đổi tên từ Indonesian Newspapers thành Nguồn tin tức, với các nguồn tin tích hợp sẵn cho mọi quốc gia. Hãy chọn quốc gia của bạn trong cài đặt NVDA.
- Nếu bạn từng dùng Indonesian Newspapers, hãy gỡ nó sau khi cài Nguồn tin tức, vì cả hai dùng cùng một phím tắt. Các nguồn tùy chỉnh của bạn được giữ lại.
