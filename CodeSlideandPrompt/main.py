"""
Example usage of GeminiClient class
"""
from core.gemini import GeminiClient
from core.logger import logger


def main():
    # ========================================
    # MENU CONFIGURATION
    # ========================================
    # Set which sample to run (1-12)
    # Set to 0 to run ALL samples sequentially
    # Set to None to show interactive menu
    sample = None
    # ========================================
    
    logger.info("=" * 60)
    logger.info("Starting AI Thuc Chien Example")
    logger.info("=" * 60)
    
    try:
        # Initialize the client (uses config from .env and config.py)
        logger.info("Initializing GeminiClient...")
        client = GeminiClient()
        
        # Show menu if sample is None
        if sample is None:
            print("\n" + "=" * 60)
            print("📋 AI Thuc Chien - Function Examples Menu")
            print("=" * 60)
            print("1.  Get API Key Information")
            print("2.  Simple Chat")
            print("3.  Chat with Custom System Message")
            print("4.  Chat with History")
            print("5.  Image Generation (Gemini-Flash)")
            print("6.  Image Generation via Chat Completions")
            print("7.  Image Generation via Gemini generateContent")
            print("8.  Image Editing")
            print("9.  Video Generation (Text-to-Video)")
            print("10. Video Generation (Image-to-Video)")
            print("11. Text-to-Speech (Zephyr voice)")
            print("12. Text-to-Speech (Coral voice, faster)")
            print("0.  Run ALL samples")
            print("=" * 60)
            sample_input = input("\nEnter sample number (0-12): ").strip()
            try:
                sample = int(sample_input)
            except ValueError:
                print("❌ Invalid input. Please enter a number between 0-12.")
                return
        
        # Validate sample number
        if sample < 0 or sample > 12:
            print(f"❌ Invalid sample number: {sample}. Please choose 0-12.")
            return
        
        # Run selected sample(s)
        samples_to_run = range(1, 13) if sample == 0 else [sample]
        
        for current_sample in samples_to_run:
            if current_sample == 1:
                # 1. Get API Key Information
                logger.info("\n" + "=" * 60)
                logger.info("1. API Key Information Example")
                logger.info("=" * 60)
                key_info = client.get_key_info()
                print(f"\n📊 API Key Information:")
                print(f"  Key Alias: {key_info['key_alias']}")
                print(f"  Spend: ${key_info['spend']}")
                print(f"  Max Budget: {key_info['max_budget']}")
                print(f"  Models: {', '.join(key_info['models']) if isinstance(key_info['models'], list) else key_info['models']}")
                print(f"  Created: {key_info['created_at']}\n")
            
            elif current_sample == 2:
                # 2. Simple chat example
                logger.info("\n" + "=" * 60)
                logger.info("2. Simple Chat Example")
                logger.info("=" * 60)
                response = client.chat("Hãy viết một câu giới thiệu về Việt Nam.")
                print(f"\n📝 Response:\n{response}\n")
            
            elif current_sample == 3:
                # 3. Chat with custom system message
                logger.info("\n" + "=" * 60)
                logger.info("3. Custom System Message Example")
                logger.info("=" * 60)
                response = client.chat(
                    user_message="Giải thích về trí tuệ nhân tạo",
                    system_message="Bạn là một giáo viên khoa học máy tính",
                    temperature=0.5
                )
                print(f"\n📝 Response:\n{response}\n")
            
            elif current_sample == 4:
                # 4. Chat with message history
                logger.info("\n" + "=" * 60)
                logger.info("4. Chat with History Example")
                logger.info("=" * 60)
                messages = [
                    {"role": "system", "content": "Bạn là một trợ lý hữu ích"},
                    {"role": "user", "content": "Xin chào!"},
                    {"role": "assistant", "content": "Xin chào! Tôi có thể giúp gì cho bạn?"},
                    {"role": "user", "content": "Hãy kể cho tôi một câu chuyện ngắn về một con robot."}
                ]
                response = client.chat_with_history(messages)
                print(f"\n📝 Response:\n{response}\n")
            
            elif current_sample == 5:
                # 5. Image generation example (Gemini-2.5-flash)
                logger.info("\n" + "=" * 60)
                logger.info("5. Image Generation Example (Gemini-2.5-flash)")
                logger.info("=" * 60)
                image_path = client.generate_image(
                    prompt="A male cartoon character with round glasses, white hair, and a scholarly appearance. in the role of a detective.",
                    aspect_ratio="1:1"
                )
                print(f"\n🖼️  Image saved to: {image_path}\n")
            
            elif current_sample == 6:
                # 6. Image generation via chat completions
                logger.info("\n" + "=" * 60)
                logger.info("6. Image Generation via Chat Completions Example")
                logger.info("=" * 60)
                chat_image_path = client.generate_image_from_chat(
                    prompt="A breathtaking scene where a majestic waterfall cascades down rugged cliffs, shimmering like silver threads under the warm sunlight. Lush greenery surrounds the falls—towering trees, vibrant flowers, and soft moss painting nature's perfect canvas. Mist rises gently, forming a magical rainbow that arches across the sky, while birds soar gracefully above as if dancing to the music of nature. A dreamlike moment that blends serenity and beauty in one stunning view."
                )
                print(f"\n🖼️  Chat image saved to: {chat_image_path}\n")
            
            elif current_sample == 7:
                # 7. Image generation using Gemini generateContent REST endpoint
                logger.info("\n" + "=" * 60)
                logger.info("7. Image Generation via Gemini generateContent Example")
                logger.info("=" * 60)
                gemini_image_path = client.generate_image_gemini_content(
                    prompt_text="A photorealistic close-up portrait of an elderly Japanese ceramicist with deep, sun-etched wrinkles and a warm, knowing smile. He is carefully inspecting a freshly glazed tea bowl. The setting is his rustic, sun-drenched workshop with pottery wheels and shelves of clay pots in the background. The scene is illuminated by soft, golden hour light streaming through a window, highlighting the fine texture of the clay and the fabric of his apron. Captured with an 85mm portrait lens, resulting in a soft, blurred background (bokeh). The overall mood is serene and masterful.",
                    aspect_ratio="9:16"
                )
                print(f"\n🖼️  Gemini content image saved to: {gemini_image_path}\n")
            
            elif current_sample == 8:
                # 8. Image Editing Example - Edit a generated image
                logger.info("\n" + "=" * 60)
                logger.info("8. Image Editing via Gemini generateContent Example")
                logger.info("=" * 60)
                # First generate an image to edit
                print("📸 Generating base image first...")
                base_image = client.generate_image_gemini_content(
                    prompt_text="A photorealistic close-up portrait of an elderly Japanese ceramicist with deep, sun-etched wrinkles and a warm, knowing smile. He is carefully inspecting a freshly glazed tea bowl. The setting is his rustic, sun-drenched workshop with pottery wheels and shelves of clay pots in the background. The scene is illuminated by soft, golden hour light streaming through a window, highlighting the fine texture of the clay and the fabric of his apron. Captured with an 85mm portrait lens, resulting in a soft, blurred background (bokeh). The overall mood is serene and masterful.",
                    aspect_ratio="9:16"
                )
                print(f"✅ Base image generated: {base_image}")
                print("🎨 Now editing the image...")
                edited_image_path = client.edit_image_gemini_content(
                    image_path=base_image,
                    edit_prompt="Add a beautiful sunset view through the window in the background, with warm golden light filling the workshop",
                    aspect_ratio="9:16"
                )
                print(f"\n🎨 Edited image saved to: {edited_image_path}\n")
            
            elif current_sample == 9:
                # 9. Video Generation Example - Generate video from text
                logger.info("\n" + "=" * 60)
                logger.info("9. Video Generation via Veo 3.0 Example")
                logger.info("=" * 60)
                print("\n⏳ Generating video... This will take 2-10 minutes.\n")
                video_path = client.generate_video(
                    prompt="A cinematic shot of a baby raccoon wearing a tiny cowboy hat, riding a miniature pony through a field of daisies at sunset. Smooth camera movement, warm lighting, magical atmosphere.",
                    aspect_ratio="16:9",
                    resolution="720p",
                    filename="raccoon_adventure.mp4"
                )
                print(f"\n🎥 Video saved to: {video_path}\n")
            
            elif current_sample == 10:
                # 10. Video Generation from Image - Animate a generated image
                logger.info("\n" + "=" * 60)
                logger.info("10. Image-to-Video Animation Example")
                logger.info("=" * 60)
                # First generate an image to animate
                print("📸 Generating base image first...")
                base_image = client.generate_image_gemini_content(
                    prompt_text="A photorealistic close-up portrait of an elderly Japanese ceramicist with deep, sun-etched wrinkles and a warm, knowing smile. He is carefully inspecting a freshly glazed tea bowl. The setting is his rustic, sun-drenched workshop with pottery wheels and shelves of clay pots in the background. The scene is illuminated by soft, golden hour light streaming through a window, highlighting the fine texture of the clay and the fabric of his apron. Captured with an 85mm portrait lens, resulting in a soft, blurred background (bokeh). The overall mood is serene and masterful.",
                    aspect_ratio="9:16"
                )
                print(f"✅ Base image generated: {base_image}")
                print("\n⏳ Animating image... This will take 2-10 minutes.\n")
                animated_video = client.generate_video(
                    prompt="The ceramicist carefully examines the tea bowl, turning it slowly in his hands. Soft smile appears on his face. Gentle movements, serene atmosphere.",
                    image_path=base_image,
                    aspect_ratio="9:16",
                    resolution="720p",
                    person_generation="allow_adult",
                    filename="ceramicist_animated.mp4"
                )
                print(f"\n🎥 Animated video saved to: {animated_video}\n")
            
            elif current_sample == 11:
                # 11. Text-to-Speech Example
                logger.info("\n" + "=" * 60)
                logger.info("11. Text-to-Speech Example")
                logger.info("=" * 60)
                audio_path = client.text_to_speech(
                    text="Xin chào, đây là một thử nghiệm chuyển văn bản thành giọng nói qua AI Thực Chiến gateway.",
                    voice="Zephyr",
                    filename="greeting.mp3"
                )
                print(f"\n🔊 Audio saved to: {audio_path}\n")
            
            elif current_sample == 12:
                # 12. Text-to-Speech with different voice and speed
                logger.info("\n" + "=" * 60)
                logger.info("12. Text-to-Speech with Custom Settings")
                logger.info("=" * 60)
                audio_path2 = client.text_to_speech(
                    text="Hello, this is an example of text to speech with a different voice and faster speed.",
                    voice="Coral",
                    speed=1.2,
                    filename="custom_speech.mp3"
                )
                print(f"\n🔊 Audio saved to: {audio_path2}\n")
        
        logger.info("=" * 60)
        if sample == 0:
            logger.info("All examples completed successfully!")
        else:
            logger.info(f"Sample {sample} completed successfully!")
        logger.info("=" * 60)
        
    except Exception as e:
        logger.exception(f"Error in main: {str(e)}")
        raise


if __name__ == "__main__":
    main()