"""
Ví dụ sinh và chỉnh sửa hình ảnh với Google Gemini API
Hỗ trợ nano-banana technique cho tiếng Việt và nhiều customization
"""
import os
import requests
import base64
from config import API_KEY, BASE_URL, get_output_path, validate_api_key

# Validate API key
validate_api_key()

def encode_image_to_base64(image_path):
    """Chuyển đổi file hình ảnh thành base64"""
    try:
        with open(image_path, 'rb') as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    except Exception as e:
        print(f"❌ Lỗi khi đọc file ảnh: {e}")
        return None

def generate_image_with_gemini(text_prompt, image_path=None, text_image_path=None, 
                              aspect_ratio="1:1", exclude_text=False, custom_config=None):
    """
    Tạo hoặc chỉnh sửa hình ảnh với Google Gemini (hỗ trợ Nano-banana technique)
    
    Args:
        text_prompt (str): Mô tả cho việc tạo/chỉnh sửa ảnh
        image_path (str, optional): Đường dẫn đến ảnh gốc (cho chỉnh sửa)
        text_image_path (str, optional): Đường dẫn đến ảnh chứa văn bản tiếng Việt
        aspect_ratio (str): Tỷ lệ khung hình (1:1, 4:3, 3:4, 16:9, 9:16, 21:9, 2:3, 3:2, 5:4, 4:5)
        exclude_text (bool): Tạo ảnh không có chữ (Nano-banana step 1)
        custom_config (dict, optional): Cấu hình tùy chỉnh cho generation
    
    Returns:
        dict: Response từ API
    """
    url = f"{BASE_URL}/gemini/v1beta/models/gemini-2.5-flash-image-preview:generateContent"
    
    headers = {
        "x-goog-api-key": API_KEY,  # Gemini sử dụng header khác
        "Content-Type": "application/json"
    }
    
    # Xử lý prompt cho Nano-banana technique
    if exclude_text:
        text_prompt += ". Do not include any text. Leave a clear, empty space or subtle placeholder area for the title text."
        print("🚫 Tạo ảnh không có chữ (Nano-banana technique)")
    
    # Tạo parts cho request
    parts = [{"text": text_prompt}]
    
    # Nếu có ảnh đầu vào, thêm vào parts
    if image_path:
        base64_image = encode_image_to_base64(image_path)
        if base64_image:
            # Tự động phát hiện MIME type
            mime_type = "image/jpeg" if image_path.lower().endswith(('.jpg', '.jpeg')) else "image/png"
            parts.append({
                "inline_data": {
                    "mime_type": mime_type,
                    "data": base64_image
                }
            })
            print(f"📷 Đang chỉnh sửa ảnh: {image_path}")
        else:
            return None
    
    # Nếu có ảnh chứa văn bản (cho Nano-banana step 3)
    if text_image_path:
        base64_text_image = encode_image_to_base64(text_image_path)
        if base64_text_image:
            mime_type = "image/jpeg" if text_image_path.lower().endswith(('.jpg', '.jpeg')) else "image/png"
            parts.append({
                "inline_data": {
                    "mime_type": mime_type, 
                    "data": base64_text_image
                }
            })
            print(f"� Sử dụng ảnh văn bản: {text_image_path}")
            # Cập nhật prompt cho việc composite text
            if not text_prompt.startswith("Add the text"):
                parts[0]["text"] = "Add the text from this image onto the cover image, keeping its original font and style. Place it in a visually fitting position. " + text_prompt
        else:
            print("⚠️ Không thể đọc ảnh văn bản, bỏ qua...")
    
    if not image_path and not text_image_path:
        print(f"🎨 Đang tạo ảnh mới từ prompt")
    
    # Tạo generation config với customization
    generation_config = {
        "imageConfig": {
            "aspectRatio": aspect_ratio
        }
    }
    
    # Áp dụng custom config nếu có
    if custom_config:
        if "imageConfig" in custom_config:
            generation_config["imageConfig"].update(custom_config["imageConfig"])
        generation_config.update({k: v for k, v in custom_config.items() if k != "imageConfig"})
    
    payload = {
        "contents": [{
            "parts": parts
        }],
        "generationConfig": generation_config
    }
    
    print(f"💭 Prompt: {text_prompt}")
    print(f"📐 Tỷ lệ khung hình: {aspect_ratio}")
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        
        result = response.json()
        print("✅ Xử lý hình ảnh thành công!")
        
        # Lưu hình ảnh kết quả
        candidates = result.get('candidates', [])
        for i, candidate in enumerate(candidates):
            content = candidate.get('content', {})
            parts = content.get('parts', [])
            
            for j, part in enumerate(parts):
                if 'inlineData' in part:
                    inline_data = part['inlineData']
                    image_data = inline_data.get('data', '')
                    if image_data:
                        filename = get_output_path(f"gemini_result_{i+1}_{j+1}.png", "image")
                        save_image_from_base64(image_data, filename)
                        print(f"💾 Đã lưu hình ảnh: {filename}")
        
        return result
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Lỗi khi gọi API: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"Response: {e.response.text}")
        return None

def save_image_from_base64(base64_string, filename):
    """Lưu hình ảnh từ base64 string"""
    try:
        image_data = base64.b64decode(base64_string)
        with open(filename, 'wb') as f:
            f.write(image_data)
    except Exception as e:
        print(f"❌ Lỗi khi lưu hình ảnh: {e}")

def create_nano_banana_workflow(base_prompt, text_content="examples/text_img.png", base_image_name="base_image.png",
                               final_image_name="final_image.png", aspect_ratio="1:1"):
    """
    Thực hiện quy trình Nano-banana hoàn chỉnh
    
    Args:
        base_prompt (str): Prompt mô tả ảnh cơ bản
        text_content (str, optional): Nội dung văn bản tiếng Việt cần thêm
        base_image_name (str): Tên file ảnh nền (không có chữ)
        final_image_name (str): Tên file ảnh cuối cùng
        aspect_ratio (str): Tỷ lệ khung hình
    
    Returns:
        tuple: (base_result, final_result) - Kết quả của 2 bước
    """
    print("🍌 Bắt đầu quy trình Nano-banana")
    print("="*50)
    
    # Bước 1: Tạo ảnh nền không có chữ
    print("📋 Bước 1: Tạo ảnh nền không có chữ")
    base_result = generate_image_with_gemini(
        text_prompt=base_prompt,
        aspect_ratio=aspect_ratio,
        exclude_text=True
    )
    
    if not base_result:
        print("❌ Không thể tạo ảnh nền")
        return None, None
    
    # Lưu ảnh nền với tên cụ thể
    candidates = base_result.get('candidates', [])
    base_image_saved = False
    for i, candidate in enumerate(candidates):
        content = candidate.get('content', {})
        parts = content.get('parts', [])
        for j, part in enumerate(parts):
            if 'inlineData' in part:
                inline_data = part['inlineData']
                image_data = inline_data.get('data', '')
                if image_data:
                    output_path = get_output_path(base_image_name, "image")
                    save_image_from_base64(image_data, output_path)
                    print(f"💾 Đã lưu ảnh nền: {output_path}")
                    base_image_saved = True
                    break
        if base_image_saved:
            break
    
    if not base_image_saved:
        print("❌ Không thể lưu ảnh nền")
        return base_result, None
    
    # Bước 2: Thông báo cho user chuẩn bị ảnh văn bản
    if text_content:
        print(f"\n📝 Bước 2: Chuẩn bị ảnh văn bản")
        print(f"💡 Tạo file ảnh PNG/JPG với nền trắng và văn bản: '{text_content}'")
        print(f"💡 Sử dụng font đẹp, màu sắc phù hợp với thiết kế")
        print(f"💡 Lưu file và cung cấp đường dẫn cho bước 3")
        return base_result, None
    
    return base_result, None

def composite_text_to_image(base_image_path, text_image_path, 
                          composite_prompt="Add the text from this image onto the base image, keeping its original font and style. Place it in a visually fitting position.",
                          output_filename="final_composite.png"):
    """
    Bước 3 của Nano-banana: Composite văn bản vào ảnh nền
    
    Args:
        base_image_path (str): Đường dẫn ảnh nền (không có chữ)
        text_image_path (str): Đường dẫn ảnh chứa văn bản
        composite_prompt (str): Prompt cho việc composite
        output_filename (str): Tên file đầu ra
    
    Returns:
        dict: Kết quả từ API
    """
    print("📋 Bước 3: Composite văn bản vào ảnh nền")
    
    result = generate_image_with_gemini(
        text_prompt=composite_prompt,
        image_path=base_image_path,
        text_image_path=text_image_path
    )
    
    if result:
        # Lưu kết quả cuối cùng
        candidates = result.get('candidates', [])
        for i, candidate in enumerate(candidates):
            content = candidate.get('content', {})
            parts = content.get('parts', [])
            for j, part in enumerate(parts):
                if 'inlineData' in part:
                    inline_data = part['inlineData']
                    image_data = inline_data.get('data', '')
                    if image_data:
                        output_path = get_output_path(output_filename, "image")
                        save_image_from_base64(image_data, output_path)
                        print(f"🎉 Đã tạo ảnh cuối cùng: {output_path}")
                        return result
    
    return result

def get_supported_aspect_ratios():
    """Trả về danh sách các tỷ lệ khung hình được hỗ trợ"""
    return {
        "1:1": "Vuông (Instagram post, avatar)",
        "4:3": "Ngang tiêu chuẩn (presentation, desktop wallpaper)", 
        "3:4": "Dọc tiêu chuẩn (poster, mobile wallpaper)",
        "16:9": "Ngang rộng (YouTube thumbnail, TV screen)",
        "9:16": "Dọc rộng (Instagram story, TikTok)",
        "21:9": "Siêu rộng (cinematic, ultrawide monitor)",
        "3:2": "Nhiếp ảnh truyền thống",
        "2:3": "Portrait nhiếp ảnh",
        "5:4": "Vuông rộng",
        "4:5": "Portrait gần vuông"
    }

def create_custom_config(seed=None, temperature=None, top_p=None, top_k=None):
    """
    Tạo custom config cho generation
    
    Args:
        seed (int, optional): Seed cho reproducible results
        temperature (float, optional): Creativity level (0.0-1.0)
        top_p (float, optional): Nucleus sampling (0.0-1.0)
        top_k (int, optional): Top-k sampling
    
    Returns:
        dict: Custom configuration
    """
    config = {}
    
    if seed is not None:
        config["seed"] = seed
    if temperature is not None:
        config["temperature"] = temperature
    if top_p is not None:
        config["top_p"] = top_p
    if top_k is not None:
        config["top_k"] = top_k
    
    return config if config else None

def main():
    """Chạy ví dụ sinh ảnh và chỉnh sửa với Gemini (Enhanced version)"""
    print("🚀 Bắt đầu demo sinh ảnh và chỉnh sửa với Gemini (Nâng cao)")
    print("="*70)
    
    # # Hiển thị tỷ lệ khung hình có sẵn
    # print("📐 Các tỷ lệ khung hình được hỗ trợ:")
    # for ratio, desc in get_supported_aspect_ratios().items():
    #     print(f"   {ratio}: {desc}")
    # print()
    
    # # Ví dụ 1: Tạo ảnh cơ bản
    # print("🎨 Ví dụ 1: Tạo ảnh cơ bản")
    # result1 = generate_image_with_gemini(
    #     text_prompt="Một nghệ sĩ gốm sứ người Nhật đang làm việc trong xưởng, ánh sáng golden hour chiếu qua cửa sổ, phong cách nhiếp ảnh chân dung chuyên nghiệp với ống kính 85mm, độ sâu trường ảnh shallow",
    #     aspect_ratio="4:3"
    # )
    
    # print("\n" + "="*70)
    
    # # Ví dụ 2: Tạo ảnh với custom config
    # print("⚙️ Ví dụ 2: Tạo ảnh với cấu hình tùy chỉnh")
    # custom_config = create_custom_config(temperature=0.8)
    # result2 = generate_image_with_gemini(
    #     text_prompt="Cảnh hoàng hôn trên biển với thuyền buồm cổ điển, sóng vỗ nhẹ, chim hải âu bay lượn, phong cảnh lãng mạn",
    #     aspect_ratio="16:9",
    #     custom_config=custom_config
    # )
    
    # print("\n" + "="*70)
    
    # # Ví dụ 3: Nano-banana technique - Tạo ảnh không có chữ
    # print("🍌 Ví dụ 3: Nano-banana technique - Tạo ảnh bìa không có chữ")
    # result3 = generate_image_with_gemini(
    #     text_prompt="Comic book cover illustration. A girl stands alone on a rooftop at sunset, wind blowing through her hair, holding an old fading photograph. The city skyline glows under the orange and purple sky. Soft lighting, emotional atmosphere, cinematic composition. Semi-realistic manga style",
    #     aspect_ratio="3:4",
    #     exclude_text=True
    # )
    
    print("\n" + "="*70)
    
    # Ví dụ 4: Quy trình Nano-banana hoàn chỉnh
    print("🍌 Ví dụ 4: Quy trình Nano-banana hoàn chỉnh")
    base_result, final_result = create_nano_banana_workflow(
        base_prompt="Modern cafe interior with warm lighting, wooden furniture, plants, cozy atmosphere, space for title text at the top",
        text_content="CAFE HÀ NỘI",
        base_image_name="cafe_base.png",
        aspect_ratio="4:3"
    )
    
    print("\n" + "="*70)
    
    # Ví dụ 5: Chỉnh sửa ảnh (nếu có ảnh đầu vào)
    print("✏️ Ví dụ 5: Chỉnh sửa ảnh có sẵn")
    print("💡 Để test chỉnh sửa ảnh, uncomment code dưới và cung cấp file ảnh:")
    print("""
    # result5 = generate_image_with_gemini(
    #     text_prompt="Add cyberpunk neon effects, rain, and futuristic elements to this image",
    #     image_path="input_image.jpg",
    #     aspect_ratio="1:1"
    # )
    """)
    
    print("\n" + "="*70)
    
    # Ví dụ 6: Composite text (nếu có file text image)
    print("📝 Ví dụ 6: Composite văn bản tiếng Việt")
    print("💡 Để test composite text, cần có 2 file:")
    print("   1. base_image.png (ảnh nền không có chữ)")
    print("   2. text_image.png (ảnh chứa văn bản tiếng Việt)")
    print("   Sau đó uncomment code:")
    print("""
    result6 = composite_text_to_image(
        base_image_path="base_image.png",
        text_image_path="text_image.png", 
        composite_prompt="Add the text from this image onto the base image, keeping its original font and style, change color to golden yellow. Place it in a visually fitting position.",
        output_filename="final_with_text.png"
    )
    """)
    result6 = composite_text_to_image(
        base_image_path="output/images/cafe_base.png",
        text_image_path="examples/text_img.png", 
        composite_prompt="Add the text from this image onto the base image, keeping its original font and style, change color to golden yellow. Place it in a visually fitting position.",
        output_filename="final_with_text.png"
    )
    
    print("\n🎉 Hoàn thành demo Gemini image generation nâng cao!")
    print("\n📝 Hướng dẫn sử dụng:")
    print("✅ Tạo ảnh cơ bản: Chỉ cần text_prompt và aspect_ratio")
    print("✅ Custom config: Sử dụng create_custom_config() cho các tham số nâng cao")
    print("✅ Nano-banana technique: exclude_text=True để tạo ảnh không có chữ")
    print("✅ Chỉnh sửa ảnh: Cung cấp image_path")
    print("✅ Composite text: Sử dụng composite_text_to_image()")
    print("\n🍌 Nano-banana workflow cho tiếng Việt:")
    print("1. Tạo ảnh nền không có chữ (exclude_text=True)")
    print("2. Tạo ảnh văn bản tiếng Việt bằng công cụ khác")
    print("3. Composite 2 ảnh lại với nhau")
    print("\n🔧 Customization options:")
    print("- aspect_ratio: Tỷ lệ khung hình")
    print("- custom_config: Temperature, top_p, top_k, seed")
    print("- exclude_text: Loại bỏ text khỏi ảnh")
    print("- text_image_path: Ảnh văn bản để composite")

if __name__ == "__main__":
    main()