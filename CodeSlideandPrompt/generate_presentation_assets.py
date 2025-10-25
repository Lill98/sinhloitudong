import os
import time
from core.gemini import GeminiClient
from core.logger import logger
# from core.image_generation_gemini import composite_text_to_image


# Define output directory for all generated assets
ASSETS_DIR = "output/presentation_assets"

def generate_slide_1_assets(client: GeminiClient):
    """Generates assets for Slide 1: Title Slide"""
    logger.info("--- Generating assets for Slide 1: Title Slide ---")
    output_path = os.path.join(ASSETS_DIR, "slide_01_background.png")
    
    prompt = """
    A minimalist and elegant key visual for a corporate presentation background, celebrating the Tet holiday. The image features a single, beautifully rendered digital golden apricot blossom branch extending from the left side across a clean, textured off-white background. The blossoms are subtly and magically transforming into glowing, abstract golden coins that seem to float gently in the air. The style is modern, sophisticated, and clean, reflecting a leading technology bank. The lighting is soft and ambient. No text. Aspect ratio 16:9.
    """
    
    client.generate_image_gemini_content(
        prompt_text=prompt,
        aspect_ratio="16:9",
        filename=output_path,
        optimize_prompt=False # The prompt is already well-defined
    )
    logger.info("Slide 1 assets generated successfully.")

def generate_slide_2_assets(client: GeminiClient):
    """Generates assets for Slide 2: Big Idea & Objectives"""
    logger.info("--- Generating assets for Slide 2: Big Idea & Objectives ---")
    output_path = os.path.join(ASSETS_DIR, "slide_02_visual.png")

    prompt = """
    Abstract digital art, minimalist style. A gentle stream of golden light and stylized coins flows from a modern, geometric red envelope icon into a glowing, secure house icon. The background is a clean, solid off-white (#F8F8F8). The composition is balanced and clean, symbolizing financial safety and prosperity. No text. Aspect ratio 4:3.
    """

    client.generate_image(
        prompt=prompt,
        aspect_ratio="4:3",
        filename=output_path,
        optimize_prompt=False
    )
    logger.info("Slide 2 assets generated successfully.")

def generate_slide_3_assets(client: GeminiClient):
    """Generates assets for Slide 3: CVP"""
    logger.info("--- Generating assets for Slide 3: CVP ---")
    
    prompts = {
        "icon_loc_xuan": "A simple, flat design icon. A vibrant green sprout grows from a single golden coin. The design is clean with bold lines, enclosed in a circle on a transparent background. No text. Aspect ratio 1:1.",
        "icon_an_tam": "A simple, flat design icon. A stylized family of three figures standing together under a protective roof shape. The design is clean with bold lines, enclosed in a circle on a transparent background. No text. Aspect ratio 1:1.",
        "icon_sung_tuc": "A simple, flat design icon. A rising bar chart with an arrow pointing upwards, with a golden coin symbol at the peak. The design is clean with bold lines, enclosed in a circle on a transparent background. No text. Aspect ratio 1:1."
    }

    for name, prompt in prompts.items():
        output_path = os.path.join(ASSETS_DIR, f"slide_03_{name}.png")
        client.generate_image(
            prompt=prompt,
            aspect_ratio="1:1",
            filename=output_path,
            optimize_prompt=False
        )
        time.sleep(2) # Add a small delay between requests

    logger.info("Slide 3 assets generated successfully.")

def generate_slide_4_assets(client: GeminiClient):
    """Generates assets for Slide 4: Target Audience"""
    logger.info("--- Generating assets for Slide 4: Target Audience ---")

    prompts = {
        "persona_1": "Photorealistic portrait of a young, confident Vietnamese professional male in his late 20s, smiling warmly. He is in a modern co-working space during Tet, with subtle decorations like a small apricot blossom branch in the background. Soft, natural lighting. No text. Aspect ratio 1:1.",
        "persona_2": "Photorealistic portrait of a young, happy Vietnamese family (father, mother, a 5-year-old child) celebrating Tet at home. They are looking at the camera and smiling. The background is a cozy living room with Tet decorations. Warm, joyful atmosphere. No text. Aspect ratio 1:1."
    }

    for name, prompt in prompts.items():
        output_path = os.path.join(ASSETS_DIR, f"slide_04_{name}.png")
        client.generate_image_gemini_content(
            prompt_text=prompt,
            aspect_ratio="1:1",
            filename=output_path,
            optimize_prompt=False
        )
        time.sleep(2)

    logger.info("Slide 4 assets generated successfully.")
    
def generate_slide_5_assets(client: GeminiClient):
    """Generates assets for Slide 5: Main Messages"""
    logger.info("--- Generating assets for Slide 5: Main Messages ---")
    
    prompts = {
        "visual_1_lixi": "A stylized, 3D icon of a hand placing a golden coin into a digital piggy bank that has a small green sprout growing on top. The style is modern and clean, on a transparent background. No text. Aspect ratio 1:1.",
        "visual_2_thanhthoi": "A stylized, 3D icon of a person relaxing comfortably in a hammock, with a shield icon having a currency symbol inside floating nearby. The style is modern and clean, on a transparent background. No text. Aspect ratio 1:1.",
        "visual_3_khaixuan": "A stylized, 3D icon of a rocket made of golden coins taking off, leaving a trail of sparkles. The style is modern and clean, on a transparent background. No text. Aspect ratio 1:1."
    }

    for name, prompt in prompts.items():
        output_path = os.path.join(ASSETS_DIR, f"slide_05_{name}.png")
        client.generate_image(
            prompt=prompt,
            aspect_ratio="1:1",
            filename=output_path,
            optimize_prompt=False
        )
        time.sleep(2)

    logger.info("Slide 5 assets generated successfully.")

def generate_slide_6_assets(client: GeminiClient):
    """Generates assets for Slide 6: Social Media Ad"""
    logger.info("--- Generating assets for Slide 6: Social Media Ad ---")
    output_path = os.path.join(ASSETS_DIR, "slide_06_ad_base_image.png")
    
    prompt = """
    A heartwarming, photorealistic shot of a modern Vietnamese family of three generations celebrating Tet. The granddaughter is showing her smiling grandmother the Techcombank app on a smartphone. The phone screen is brightly lit but blank (placeholder for mockup). They are all gathered in a cozy, beautifully decorated living room. Warm, golden lighting. No text or logos. Aspect ratio 1:1.
    """

    client.generate_image_gemini_content(
        prompt_text=prompt,
        aspect_ratio="1:1",
        filename=output_path,
        optimize_prompt=False
    )
    logger.info("Slide 6 assets generated successfully.")

def generate_slide_7_assets(client: GeminiClient):
    """Generates assets for Slide 7: Communication Channels & AI Mockup"""
    logger.info("--- Generating assets for Slide 7: Communication Channels & AI Mockup ---")
    
    # 1. Generate the mind map visual
    mindmap_output_path = os.path.join(ASSETS_DIR, "slide_07_mindmap.png")
    mindmap_prompt = """
    A clean and modern mind map illustration for a marketing presentation. The central node is a red circle. Three main branches extend from it, leading to smaller nodes. The style is minimalist flat design, using Techcombank's color palette (red #EE1B2E, dark grey, and light grey) on a white background. The image should represent concepts like 'Social Media', 'In-App', and 'In-Branch Activities' without using any actual text, only abstract shapes and lines. Professional and corporate look. Aspect ratio 4:3.
    """
    client.generate_image(
        prompt=mindmap_prompt,
        aspect_ratio="4:3",
        filename=mindmap_output_path,
        optimize_prompt=False
    )
    logger.info(f"Generated mind map at: {mindmap_output_path}")
    time.sleep(2)

    # 2. Generate the UI mockup for the AI feature
    mockup_output_path = os.path.join(ASSETS_DIR, "slide_07_ui_mockup.png")
    mockup_prompt = """
    A high-fidelity UI mockup of a mobile app screen. The feature is titled 'Tạo Lời Chúc Tết Thịnh Vượng'. The screen has two text input fields labeled 'Tên của bạn' and 'Điều ước năm mới'. Below is a prominent red button with the text 'Tạo Lời Chúc'. The design is clean, modern, and minimalist, adhering to Techcombank's brand guidelines, using a white and light grey background with red accents for buttons and interactive elements. The font should be clean and sans-serif. No placeholder text inside the input fields. Aspect ratio 9:16.
    """
    client.generate_image_gemini_content(
        prompt_text=mockup_prompt,
        aspect_ratio="9:16",
        filename=mockup_output_path,
        optimize_prompt=False
    )
    logger.info(f"Generated UI mockup at: {mockup_output_path}")

    logger.info("Slide 7 assets generated successfully.")

def generate_slide_8_assets(client: GeminiClient):
    """Generates assets for Slide 8: Storyboard"""
    logger.info("--- Generating assets for Slide 8: Storyboard ---")

    prompts = {
        "scene_1": "Cinematic shot, a young Vietnamese woman sitting in a modern apartment, looking thoughtfully at a red envelope containing money in her hands. The atmosphere is contemplative. No text. Aspect ratio 16:9.",
        "scene_2": "Magical realism, cinematic style. A glowing, golden sapling is seen growing out of a smartphone screen which displays a modern banking app interface. The background is softly blurred. No text. Aspect ratio 16:9.",
        "scene_3": "Cinematic shot, the same young woman from scene 1 is now looking out her window with a confident and serene smile. Outside, a beautiful, stylized golden apricot tree is in full bloom. The lighting is warm and hopeful. No text. Aspect ratio 16:9."
    }

    for name, prompt in prompts.items():
        output_path = os.path.join(ASSETS_DIR, f"slide_08_{name}.png")
        client.generate_image(
            prompt=prompt,
            aspect_ratio="16:9",
            filename=output_path,
            optimize_prompt=False
        )
        time.sleep(2)

    logger.info("Generating voiceover for Slide 8...")
    voiceover_text = "Thưởng Tết hôm nay, gieo mầm Lộc Vàng cho ngày mai. Techcombank Sinh Lời Tự Động. Gieo Lộc hôm nay, Gặt Vàng ngày mai."
    audio_path = os.path.join(ASSETS_DIR, "slide_08_voiceover_demo.mp3")
    client.text_to_speech(
        text=voiceover_text,
        voice="Zephyr",
        filename=audio_path
    )

    logger.info("Slide 8 assets generated successfully.")

def generate_slide_9_assets(client: GeminiClient):
    """Generates assets for Slide 9: AI Experience Mockup"""
    logger.info("--- Generating assets for Slide 9: AI Experience Mockup ---")
    
    # Step 1: Generate the background image for the card
    background_path = os.path.join(ASSETS_DIR, "slide_09_card_background.png")
    bg_prompt = """
    A beautiful, elegant background for a Tet greeting card, inspired by the user's wish for 'an khang' (peace and prosperity). The image shows a serene landscape with a traditional Vietnamese house nestled among green fields, under a calm sky with apricot blossoms gently falling. The style is a gentle watercolor painting. No text. Aspect ratio 9:16.
    """
    client.generate_image(
        prompt=bg_prompt,
        aspect_ratio="9:16",
        filename=background_path,
        optimize_prompt=False
    )
    logger.info(f"Generated card background at: {background_path}")

    # Step 2: Generate the custom "câu đối" text
    logger.info("Generating 'câu đối' text...")
    caudoi_prompt = "Based on the name 'Nguyễn An' and the wish 'Năm mới an khang', create a short, meaningful, and rhyming 2-line Vietnamese new year's wish ('câu đối')."
    cau_doi = client.chat(user_message=caudoi_prompt)
    logger.info(f"Generated 'câu đối': {cau_doi}")

    # Step 3: Instruct user on how to composite the text
    logger.info("--- ACTION REQUIRED for Slide 9 Completion ---")
    print("\n" + "="*60)
    print("📝 TO-DO: Create Text Image for Slide 9")
    print("="*60)
    print(f"1. A 'câu đối' has been generated for you: '{cau_doi.strip()}'")
    print("2. Please create a new image file (e.g., using Canva, Photoshop, or any image editor).")
    print("3. The image should have a TRANSPARENT background.")
    print(f"4. Add the generated 'câu đối' text to this image. Use a nice, calligraphic font (like 'SVN-Avo TCVN').")
    print(f"5. Save this image as a PNG file, for example: '{os.path.join(ASSETS_DIR, 'slide_09_caudoi_text.png')}'")
    print("6. Once the text image is created, uncomment the code in 'run_slide_9_composition()' in this script and run it again to create the final image.")
    print("="*60 + "\n")

def run_slide_9_composition():
    """
    Runs the final step for Slide 9 after the user has created the text image.
    """
    logger.info("--- Running Slide 9 Composition (Nano-Banana Step 3) ---")
    
    base_image_path = os.path.join(ASSETS_DIR, "slide_09_card_background.png")
    # IMPORTANT: Update this path to the text image you created.
    text_image_path = os.path.join(ASSETS_DIR, "slide_09_caudoi_text.png") 
    output_filename = os.path.join(ASSETS_DIR, "slide_09_final_card.png")

    if not os.path.exists(base_image_path):
        logger.error(f"Base image not found at {base_image_path}. Please run the main generation script first.")
        return
    if not os.path.exists(text_image_path):
        logger.error(f"Text image not found at {text_image_path}. Please create it as instructed.")
        return

    composite_text_to_image(
        base_image_path=base_image_path,
        text_image_path=text_image_path,
        composite_prompt="Add the text from this image onto the base image, keeping its original font and style. Place it in a visually fitting position in the center.",
        output_filename=output_filename
    )
    logger.info("Slide 9 composition complete.")


def generate_slide_10_assets(client: GeminiClient):
    """Generates assets for Slide 10: Thank You slide"""
    logger.info("--- Generating assets for Slide 10: Thank You ---")
    
    base_image_path = os.path.join(ASSETS_DIR, "slide_01_background.png")
    if not os.path.exists(base_image_path):
        logger.warning("Slide 1 background not found, skipping slide 10 edited visual.")
        return
        
    output_path = os.path.join(ASSETS_DIR, "slide_10_background_edited.png")
    
    client.edit_image_gemini_content(
        image_path=base_image_path,
        edit_prompt="Add elegant, subtle fireworks in the background sky, in soft golden colors.",
        aspect_ratio="16:9",
        filename=output_path,
        optimize_prompt=False
    )
    logger.info("Slide 10 assets generated successfully.")

def main():
    """Main function to generate all presentation assets."""
    logger.info("=====================================================")
    logger.info("Starting Presentation Asset Generation for Techcombank")
    logger.info("=====================================================")
    
    os.makedirs(ASSETS_DIR, exist_ok=True)
    logger.info(f"Assets will be saved in: {os.path.abspath(ASSETS_DIR)}")

    try:
        client = GeminiClient()
        
        # Run asset generation for each slide
        # generate_slide_1_assets(client)
        # generate_slide_2_assets(client)
        # generate_slide_3_assets(client)
        # generate_slide_4_assets(client)
        # generate_slide_5_assets(client)
        # generate_slide_6_assets(client)
        generate_slide_7_assets(client)
        # generate_slide_8_assets(client)
        # generate_slide_9_assets(client) # This only does steps 1 & 2
        # generate_slide_10_assets(client)

        logger.info("=====================================================")
        logger.info("All primary assets have been generated successfully!")
        logger.info("Please see the instructions for completing Slide 9.")
        logger.info("=====================================================")

    except Exception as e:
        logger.exception(f"An error occurred during asset generation: {e}")

if __name__ == "__main__":
    main()
    # After creating the text image for slide 9, you can run the composition function.
    # To do this, comment out main() above and uncomment the line below.
    # run_slide_9_composition()
