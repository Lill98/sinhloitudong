# Proposal: Chiến Dịch Marketing Tết 2026 - "Lộc Vàng Gõ Cửa"

Tài liệu này trình bày chi tiết kế hoạch và nội dung cho 10 slide thuyết trình chiến dịch marketing cho sản phẩm "Techcombank Sinh lời tự động" mùa Tết 2026.

---

### **Design System (Áp dụng cho toàn bộ slide)**

- **Bảng màu (Color Palette):**
    - **Techcombank Red (chủ đạo):** `#EE1B2E`
    - **Prosperity Gold (nhấn mạnh):** `#DAA520`
    - **Neutral White (nền):** `#FFFFFF`
    - **Neutral Off-White (nền thay thế):** `#F8F8F8`
    - **Text Black (văn bản):** `#333333`
- **Phông chữ (Typography):**
    - **Primary Font:** `Be Vietnam Pro` (Phông chữ hiện đại, chuyên nghiệp và dễ đọc).
    - **Tiêu đề chính (H1):** `Be Vietnam Pro ExtraBold`, size 60-72pt.
    - **Tiêu đề phụ (H2):** `Be Vietnam Pro Bold`, size 48pt.
    - **Đề mục (H3):** `Be Vietnam Pro Medium`, size 28-32pt.
    - **Nội dung (Body):** `Be Vietnam Pro Regular`, size 18-22pt.

---

### **Slide 1: Trang Bìa (Title Slide)**

- **Nội dung:**
    - **Tiêu đề lớn:** `Chiến dịch Tết 2026: Lộc Vàng Gõ Cửa`
    - **Slogan:** `Techcombank Sinh Lời Tự Động - Gieo Lộc hôm nay, Gặt Vàng ngày mai.`
    - **Logo:** Logo Techcombank.

- **Bố cục (Layout):**
    - Hình ảnh nền chiếm toàn bộ slide.
    - Logo Techcombank được đặt ở góc trên cùng bên phải, kích thước vừa phải.
    - Tiêu đề và Slogan được căn giữa slide, tạo điểm nhấn chính.

- **Chi tiết thiết kế:**
    - **Tiêu đề:** Font `Be Vietnam Pro ExtraBold`, size 72pt, màu `Neutral White (#FFFFFF)`, có hiệu ứng đổ bóng nhẹ (subtle drop shadow) để tăng độ tương phản với nền.
    - **Slogan:** Font `Be Vietnam Pro Regular`, size 36pt, màu `Neutral White (#FFFFFF)`.
    - **Hình nền:** Mờ nhẹ (gaussian blur 2-3px) để làm nổi bật phần văn bản.

- **Visuals & AI Prompts:**
    - **Giai đoạn 1: Tạo ảnh nền (Không có chữ):**
        - **API Call:** `client.generate_image_gemini_content()`
        - **Prompt:**
          ```
          A minimalist and elegant key visual for a corporate presentation background, celebrating the Tet holiday. The image features a single, beautifully rendered digital golden apricot blossom branch extending from the left side across a clean, textured off-white background. The blossoms are subtly and magically transforming into glowing, abstract golden coins that seem to float gently in the air. The style is modern, sophisticated, and clean, reflecting a leading technology bank. The lighting is soft and ambient. No text. Aspect ratio 16:9.
          ```
    - **Giai đoạn 2: Thêm chữ (Thực hiện trên phần mềm trình chiếu):**
        - Văn bản Tiêu đề và Slogan sẽ được thêm dưới dạng các hộp văn bản (text boxes) trong PowerPoint/Google Slides, không nhúng trực tiếp vào ảnh để dễ dàng chỉnh sửa.

---

### **Slide 2: Ý Tưởng Lớn & Mục Tiêu**

- **Nội dung:**
    - **Tiêu đề:** `Ý Tưởng & Mục Tiêu`
    - **Đề mục 1:** `Ý Tưởng Lớn (Big Idea)`
    - **Nội dung 1:** `"Hiện đại hóa Lì Xì - Biến tiền mừng tuổi và tiền thưởng Tết thành khoản đầu tư sinh lời đầu tiên cho một năm mới thịnh vượng, an tâm."`
    - **Đề mục 2:** `Mục Tiêu Chiến Dịch`
    - **Nội dung 2:**
        - `Tăng 20% người dùng mới cho sản phẩm "Sinh lời tự động".`
        - `Nâng cao nhận diện Techcombank là ngân hàng số sáng tạo, thấu hiểu văn hóa Việt.`
        - `Gắn kết khách hàng qua các hoạt động tương tác cá nhân hóa bằng AI.`

- **Bố cục (Layout):**
    - Bố cục 2 cột trên nền `Neutral Off-White (#F8F8F8)`.
    - Tiêu đề slide ở trên cùng, kéo dài hết chiều rộng.
    - **Cột trái (40% chiều rộng):** Chứa đề mục và nội dung `Ý Tưởng Lớn`.
    - **Cột phải (60% chiều rộng):** Chứa đề mục và nội dung `Mục Tiêu Chiến Dịch` cùng hình ảnh minh họa nhỏ ở dưới.

- **Chi tiết thiết kế:**
    - **Tiêu đề:** Font `Be Vietnam Pro Bold`, size 48pt, màu `Techcombank Red (#EE1B2E)`.
    - **Đề mục:** Font `Be Vietnam Pro Medium`, size 28pt, màu `Text Black (#333333)`.
    - **Nội dung:** Font `Be Vietnam Pro Regular`, size 20pt, màu `Text Black (#333333)`.

- **Visuals & AI Prompts:**
    - **Vị trí:** Góc dưới cùng của cột phải.
    - **Giai đoạn 1: Tạo ảnh (Không có chữ):**
        - **API Call:** `client.generate_image()`
        - **Prompt:**
          ```
          Abstract digital art, minimalist style. A gentle stream of golden light and stylized coins flows from a modern, geometric red envelope icon into a glowing, secure house icon. The background is a clean, solid off-white (#F8F8F8). The composition is balanced and clean, symbolizing financial safety and prosperity. No text. Aspect ratio 4:3.
          ```
    - **Giai đoạn 2:** Không thêm chữ vào ảnh này.

---

### **Slide 3: Sản Phẩm "Sinh Lời Tự Động" - CVP Mùa Tết**

- **Nội dung:**
    - **Tiêu đề:** `Trái Tim Của Chiến Dịch: Sinh Lời Tự Động`
    - **CVP (Proposition):** `"An tâm Vui Tết, Lộc về mỗi ngày."`
    - **Key Points:**
        1.  `Gửi Gắm Lộc Xuân: Tiền lì xì, thưởng Tết được "gieo mầm" đúng chỗ, tự động sinh lời.`
        2.  `An Tâm Sum Vầy: Không cần lo nghĩ tài chính, dành trọn thời gian cho gia đình.`
        3.  `Khởi Đầu Sung Túc: Bắt đầu năm mới với nền tảng tài chính vững chắc, tăng trưởng.`

- **Bố cục (Layout):**
    - Dạng infographic trên nền `Neutral White (#FFFFFF)`.
    - Tiêu đề ở trên cùng.
    - CVP ở trung tâm, font chữ lớn, màu vàng nổi bật.
    - 3 Key Points được bố trí theo hàng ngang bên dưới, mỗi key point có một icon minh họa ở trên.

- **Chi tiết thiết kế:**
    - **Tiêu đề:** Font `Be Vietnam Pro Bold`, size 48pt, màu `Techcombank Red (#EE1B2E)`.
    - **CVP:** Font `Be Vietnam Pro Bold`, size 40pt, màu `Prosperity Gold (#DAA520)`.
    - **Key Points Text:** Font `Be Vietnam Pro Regular`, size 18pt, màu `Text Black (#333333)`.

- **Visuals (Icons) & AI Prompts:**
    - **Giai đoạn 1: Tạo icon (Không có chữ):**
        - **API Call:** `client.generate_image()` cho mỗi icon.
        - **Prompt Icon 1 (Lộc Xuân):** `A simple, flat design icon. A vibrant green sprout grows from a single golden coin. The design is clean with bold lines, enclosed in a circle on a transparent background. No text. Aspect ratio 1:1.`
        - **Prompt Icon 2 (An Tâm):** `A simple, flat design icon. A stylized family of three figures standing together under a protective roof shape. The design is clean with bold lines, enclosed in a circle on a transparent background. No text. Aspect ratio 1:1.`
        - **Prompt Icon 3 (Sung Túc):** `A simple, flat design icon. A rising bar chart with an arrow pointing upwards, with a golden coin symbol at the peak. The design is clean with bold lines, enclosed in a circle on a transparent background. No text. Aspect ratio 1:1.`
    - **Giai đoạn 2:** Không thêm chữ vào các icon này.

---

### **Slide 4: Chân Dung Khách Hàng Mục Tiêu**

- **Nội dung:**
    - **Tiêu đề:** `Họ Là Ai?`
    - **Persona 1:** `NGƯỜI TRẺ (25-35): "Tết này mình khác" - Tìm kiếm giải pháp tài chính thông minh, dễ sử dụng để tiền thưởng Tết sinh lời.`
    - **Persona 2:** `GIA ĐÌNH TRẺ (30-45): "Lì xì cho tương lai con" - Dùng tiền mừng tuổi của con để mở tài khoản tiết kiệm, dạy con về tài chính.`

- **Bố cục (Layout):**
    - Bố cục 2 cột song song trên nền `Neutral Off-White (#F8F8F8)`.
    - Mỗi cột đại diện cho một persona, bao gồm ảnh đại diện, tiêu đề và mô tả.
    - Ảnh đại diện dạng tròn.

- **Chi tiết thiết kế:**
    - **Tiêu đề slide:** Font `Be Vietnam Pro Bold`, size 48pt, màu `Techcombank Red (#EE1B2E)`.
    - **Tiêu đề Persona:** Font `Be Vietnam Pro Medium`, size 24pt, màu `Text Black (#333333)`.
    - **Mô tả Persona:** Font `Be Vietnam Pro Regular`, size 18pt, màu `Text Black (#333333)`.

- **Visuals & AI Prompts:**
    - **Giai đoạn 1: Tạo ảnh chân dung (Không có chữ):**
        - **API Call:** `client.generate_image_gemini_content()`
        - **Prompt Persona 1:** `Photorealistic portrait of a young, confident Vietnamese professional male in his late 20s, smiling warmly. He is in a modern co-working space during Tet, with subtle decorations like a small apricot blossom branch in the background. Soft, natural lighting. No text. Aspect ratio 1:1.`
        - **Prompt Persona 2:** `Photorealistic portrait of a young, happy Vietnamese family (father, mother, a 5-year-old child) celebrating Tet at home. They are looking at the camera and smiling. The background is a cozy living room with Tet decorations. Warm, joyful atmosphere. No text. Aspect ratio 1:1.`
    - **Giai đoạn 2:** Không thêm chữ vào ảnh. Ảnh sẽ được cắt theo dạng tròn trong phần mềm trình chiếu.

---

### **Slide 5: Thông Điệp Chính**

- **Nội dung:**
    - **Tiêu đề:** `Lời Muốn Nói`
    - **Slogan (Nhắc lại):** `Gieo Lộc hôm nay, Gặt Vàng ngày mai.`
    - **Thông điệp 1:** `Lì Xì Thông Minh: Đầu tư tiền mừng tuổi cho một tương lai tài lộc.`
    - **Thông điệp 2:** `Tết Thảnh Thơi: Tài chính tự động, an tâm sum vầy.`
    - **Thông điệp 3:** `Khai Xuân Như Ý: Khởi đầu năm mới với sự tăng trưởng tài chính vững vàng.`

- **Bố cục (Layout):**
    - Bố cục 3 cột trên nền `Neutral White (#FFFFFF)`.
    - Tiêu đề và slogan ở trên cùng.
    - Mỗi cột chứa một thông điệp chính cùng một visual nhỏ minh họa bên trên.

- **Chi tiết thiết kế:**
    - **Tiêu đề:** Font `Be Vietnam Pro Bold`, size 48pt, màu `Techcombank Red (#EE1B2E)`.
    - **Slogan:** Font `Be Vietnam Pro Regular`, size 28pt, màu `Text Black (#333333)`.
    - **Thông điệp:** Font `Be Vietnam Pro Regular`, size 20pt, màu `Text Black (#333333)`, căn giữa trong mỗi cột.

- **Visuals & AI Prompts:**
    - **Giai đoạn 1: Tạo ảnh (Không có chữ):**
        - **API Call:** `client.generate_image()`
        - **Prompt Visual 1 (Lì Xì):** `A stylized, 3D icon of a hand placing a golden coin into a digital piggy bank that has a small green sprout growing on top. The style is modern and clean, on a transparent background. No text. Aspect ratio 1:1.`
        - **Prompt Visual 2 (Thảnh Thơi):** `A stylized, 3D icon of a person relaxing comfortably in a hammock, with a shield icon having a currency symbol inside floating nearby. The style is modern and clean, on a transparent background. No text. Aspect ratio 1:1.`
        - **Prompt Visual 3 (Khai Xuân):** `A stylized, 3D icon of a rocket made of golden coins taking off, leaving a trail of sparkles. The style is modern and clean, on a transparent background. No text. Aspect ratio 1:1.`
    - **Giai đoạn 2:** Không thêm chữ vào ảnh.

---

### **Slide 6: Mẫu Quảng Cáo Social Media**

- **Nội dung:**
    - **Tiêu đề:** `Mẫu Quảng Cáo: "Lì Xì Lớn"`
    - **Ad Copy:** `"Tết này, lì xì cho tương lai của cả nhà! Gửi tiết kiệm 'Sinh Lời Tự Động' ngay hôm nay để Lộc Vàng gõ cửa mỗi ngày. Mở ngay!"`
    - **Call-to-Action:** `Tìm hiểu thêm`

- **Bố cục (Layout):**
    - Mockup một bài đăng trên Instagram/Facebook trên nền `Neutral Off-White (#F8F8F8)`.
    - Mockup hiển thị đầy đủ ảnh, ad copy, logo Techcombank, và các nút tương tác.

- **Chi tiết thiết kế:**
    - **Ad Copy Font:** `System Font (e.g., San Francisco for iOS, Roboto for Android)`, size 16pt, màu `Text Black (#333333)`.

- **Visuals & AI Prompts:**
    - **Giai đoạn 1: Tạo ảnh quảng cáo (Chưa có logo và text):**
        - **API Call:** `client.generate_image_gemini_content()`
        - **Prompt:**
          ```
          A heartwarming, photorealistic shot of a modern Vietnamese family of three generations celebrating Tet. The granddaughter is showing her smiling grandmother the Techcombank app on a smartphone. The phone screen is brightly lit but blank (placeholder for mockup). They are all gathered in a cozy, beautifully decorated living room. Warm, golden lighting. No text or logos. Aspect ratio 1:1.
          ```
    - **Giai đoạn 2: Thêm UI và Logo (Thực hiện trên công cụ thiết kế như Figma/Photoshop):**
        - Chèn giao diện giả (mockup UI) của ứng dụng Techcombank lên màn hình điện thoại trống. Giao diện này có thể ghi: `"Lộc vàng +500.000đ"`.
        - Thêm logo Techcombank ở góc trên cùng bên phải của ảnh.

---

### **Slide 7: Kênh Truyền Thông & Cá Nhân Hóa GenAI**

- **Nội dung:**
    - **Tiêu đề:** `Lan Tỏa Thông Điệp`
    - **Kênh Chính:** `1. Mạng xã hội (Facebook, TikTok)`, `2. Ứng dụng Techcombank`, `3. Hoạt động tại chi nhánh`.
    - **Ứng dụng GenAI:** `"Tạo Lời Chúc Tết Thịnh Vượng": Một mini-website/tính năng cho phép người dùng nhập tên, AI sẽ tạo câu đối/lời chúc Tết độc đáo kèm thiệp chúc do AI tạo riêng.`

- **Bố cục (Layout):**
    - Bố cục 2 phần.
    - **Bên trái:** Sơ đồ tư duy (mind map) các kênh truyền thông chính.
    - **Bên phải:** Mockup giao diện của tính năng "Tạo Lời Chúc Tết Thịnh Vượng".

- **Chi tiết thiết kế:**
    - **Tiêu đề:** Font `Be Vietnam Pro Bold`, size 48pt, màu `Techcombank Red (#EE1B2E)`.
    - **Nội dung:** Font `Be Vietnam Pro Regular`, size 20pt, màu `Text Black (#333333)`.
    - **Mockup UI:** Thiết kế sạch sẽ, hiện đại theo Design System của Techcombank.

- **Visuals & AI Prompts (cho Mockup):**
    - **Giai đoạn 1: Tạo ảnh nền cho thiệp (Không có chữ):**
        - **API Call:** `client.generate_image()`
        - **Prompt:**
          ```
          A beautiful, elegant background for a Tet greeting card. Features traditional Vietnamese Tet patterns like Dong Ho paintings, but with a modern, minimalist interpretation. The color palette is soft gold and Techcombank red on an off-white background. The center is left relatively empty to accommodate text. No text. Aspect ratio 9:16.
          ```
    - **Giai đoạn 2:** Giao diện người dùng sẽ được thiết kế trên Figma. Hình ảnh nền trên sẽ được sử dụng trong thiệp được tạo ra. Văn bản lời chúc (do `client.chat()` tạo) sẽ được thêm vào thiệp.

---

### **Slide 8: Kịch Bản Video Quảng Cáo 30s**

- **Nội dung:**
    - **Tiêu đề:** `Câu chuyện "Mầm Lộc" (Storyboard)`
    - **Cảnh 1 (0-10s):** Cô gái trẻ nhận thưởng Tết, băn khoăn.
    - **Cảnh 2 (10-25s):** Cô gái dùng app Techcombank, tiền biến thành mầm cây vàng lớn nhanh.
    - **Cảnh 3 (25-30s):** Mầm cây thành cây vàng sum suê, cô gái an tâm. Hiện slogan.
    - **Voiceover:** `"Thưởng Tết hôm nay, gieo mầm Lộc Vàng cho ngày mai..."`

- **Bố cục (Layout):**
    - Dạng storyboard 3 cột, mỗi cột là một cảnh.
    - Mỗi cột có hình ảnh minh họa, mô tả hành động và lời thoại/âm thanh.

- **Chi tiết thiết kế:**
    - Sử dụng font chữ và màu sắc nhất quán.

- **Visuals & AI Prompts:**
    - **Giai đoạn 1: Tạo ảnh cho từng cảnh (Không có chữ):**
        - **API Call:** `client.generate_image()`
        - **Prompt Cảnh 1:** `Cinematic shot, a young Vietnamese woman sitting in a modern apartment, looking thoughtfully at a red envelope containing money in her hands. The atmosphere is contemplative. No text. Aspect ratio 16:9.`
        - **Prompt Cảnh 2:** `Magical realism, cinematic style. A glowing, golden sapling is seen growing out of a smartphone screen which displays a modern banking app interface. The background is softly blurred. No text. Aspect ratio 16:9.`
        - **Prompt Cảnh 3:** `Cinematic shot, the same young woman from scene 1 is now looking out her window with a confident and serene smile. Outside, a beautiful, stylized golden apricot tree is in full bloom. The lighting is warm and hopeful. No text. Aspect ratio 16:9.`
    - **Giai đoạn 2:** Slogan và logo sẽ được thêm vào ở cảnh cuối cùng trong quá trình dựng video.
- **AI Integration:**
    - **Voiceover Demo:** Dùng `client.text_to_speech(text="Thưởng Tết hôm nay, gieo mầm Lộc Vàng cho ngày mai. Techcombank Sinh Lời Tự Động. Gieo Lộc hôm nay, Gặt Vàng ngày mai.", voice="Zephyr")` để tạo file âm thanh mẫu.

---

### **Slide 9: Minh Họa Trải Nghiệm AI**

- **Nội dung:**
    - **Tiêu đề:** `Trải Nghiệm AI: Thiệp Tết Của Riêng Bạn`
    - **Mockup 1 (Input):** Giao diện người dùng nhập tên (`Nguyễn An`) và mong ước (`Năm mới an khang`).
    - **Mockup 2 (Output):** Màn hình hiển thị thiệp được tạo ra với câu đối và hình ảnh độc đáo.
        - **Câu đối AI tạo:** `"An nhiên gieo lộc Tết - Khang trang đón xuân về."`
        - **Nút:** `Chia sẻ lên Facebook`

- **Bố cục (Layout):**
    - Mockup 2 màn hình điện thoại đặt cạnh nhau trên nền `Neutral Off-White (#F8F8F8)`.
    - Màn hình bên trái là "Input", bên phải là "Output".

- **Chi tiết thiết kế:**
    - **UI/UX:** Giao diện sạch sẽ, thân thiện, các nút bấm rõ ràng.
    - **Câu đối:** Font `SVN-Avo TCVN` (font thư pháp Việt hóa), màu `Text Black (#333333)`.

- **Visuals & AI Prompts (cho ảnh trong thiệp):**
    - **Giai đoạn 1: Tạo ảnh cho thiệp (Không có chữ):**
        - **API Call:** `client.generate_image()`
        - **Prompt:**
          ```
          A beautiful, elegant background for a Tet greeting card, inspired by the user's wish for 'an khang' (peace and prosperity). The image shows a serene landscape with a traditional Vietnamese house nestled among green fields, under a calm sky with apricot blossoms gently falling. The style is a gentle watercolor painting. No text. Aspect ratio 9:16.
          ```
    - **Giai đoạn 2: Thêm câu đối vào ảnh:**
        - **API Call:** (Giả định) `add_text_to_image()`
        - **Parameters:**
            - `image_path`: (đường dẫn ảnh từ Giai đoạn 1)
            - `text`: "An nhiên gieo lộc Tết - Khang trang đón xuân về."
            - `font`: `SVN-Avo TCVN`, size 48pt, color `#333333`.
            - `position`: `center`.

---

### **Slide 10: Tổng Kết & Cảm Ơn**

- **Nội dung:**
    - **Tiêu đề:** `Tóm Tắt & Kêu Gọi Hành Động`
    - **Tóm tắt:** `Chiến dịch "Lộc Vàng Gõ Cửa" sẽ giúp "Techcombank Sinh lời tự động" trở thành sản phẩm tài chính hàng đầu mùa Tết 2026 thông qua ý tưởng sáng tạo và ứng dụng AI đột phá.`
    - **Thông điệp cuối:** `Let's make it happen!`
    - **Cảm ơn:** `Trân trọng cảm ơn.`

- **Bố cục (Layout):**
    - Tối giản, sang trọng, trên nền hình ảnh chủ đạo của chiến dịch (từ Slide 1).
    - Nội dung được căn giữa.

- **Chi tiết thiết kế:**
    - **Tiêu đề:** Font `Be Vietnam Pro Bold`, size 48pt, màu `Neutral White (#FFFFFF)`.
    - **Nội dung:** Font `Be Vietnam Pro Regular`, size 22pt, màu `Neutral White (#FFFFFF)`.

- **Visuals & AI Prompts:**
    - Sử dụng lại Key Visual từ Slide 1.
    - **(Tùy chọn) Giai đoạn 1: Tạo biến thể của Key Visual:**
        - **API Call:** `client.edit_image_gemini_content()`
        - **Parameters:**
            - `image_path`: (đường dẫn Key Visual từ Slide 1)
            - `edit_prompt`: "Add elegant, subtle fireworks in the background sky, in soft golden colors."
    - **Giai đoạn 2:** Thêm văn bản lên trên trong phần mềm trình chiếu.
