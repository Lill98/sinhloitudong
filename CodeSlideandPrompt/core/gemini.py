from openai import OpenAI
import base64
import os
import time
from pathlib import Path
from core.config import (
    API_KEY,
    BASE_URL,
    DEFAULT_MODEL,
    DEFAULT_TEMPERATURE,
    DEFAULT_MAX_TOKENS,
    DEFAULT_SYSTEM_MESSAGE,
    OUTPUT_IMAGES_DIR,
    OUTPUT_VIDEOS_DIR,
    OUTPUT_AUDIO_DIR
)
from core.logger import logger
import requests


class GeminiClient:
    """
    Client class for interacting with Gemini API through OpenAI interface
    """
    
    def __init__(self, api_key=None, base_url=None, model=None):
        """
        Initialize the Gemini client
        
        Args:
            api_key: API key for authentication (uses config default if not provided)
            base_url: Base URL for API (uses config default if not provided)
            model: Model to use (uses config default if not provided)
        """
        self.api_key = api_key or API_KEY
        self.base_url = base_url or BASE_URL
        self.model = model or DEFAULT_MODEL
        
        if not self.api_key:
            logger.error("API key is missing")
            raise ValueError("API key is required. Please set it in .env file or pass it as parameter.")
        
        logger.info(f"Initializing GeminiClient with model: {self.model}")
        logger.debug(f"Base URL: {self.base_url}")
        
        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url
        )
        
        logger.info("GeminiClient initialized successfully")
    
    def optimize_prompt(self, prompt, task_type="general"):
        """
        Optimize a user prompt to improve quality and results
        
        This method uses Gemini to enhance user prompts before executing the actual task.
        It makes prompts more detailed, specific, and effective for better AI-generated results.
        
        Args:
            prompt: The original user prompt to optimize
            task_type: Type of task - "image_generation", "image_editing", "video_generation", 
                      "chat", or "general" (default: "general")
            
        Returns:
            Optimized prompt string
        """
        logger.info(f"Optimizing prompt for task type: {task_type}")
        logger.debug(f"Original prompt: {prompt[:150]}..." if len(prompt) > 150 else f"Original prompt: {prompt}")
        
        # Task-specific optimization instructions
        optimization_instructions = {
            "image_generation": """You are a prompt optimization expert for AI image generation models like Imagen and DALL-E.

Improve the following image generation prompt by:
1. Adding specific visual details (lighting, colors, textures, composition)
2. Including artistic style references when appropriate
3. Specifying camera angles or perspective if relevant
4. Adding atmosphere and mood descriptors
5. Making technical specifications clear (photorealistic, illustration, 3D render, etc.)
6. Keeping the core idea but making it more vivid and detailed

Return ONLY the optimized prompt without explanations or additional text.""",

            "image_editing": """You are a prompt optimization expert for AI image editing tasks.

Improve the following image editing instruction by:
1. Being very specific about what changes to make
2. Describing exactly what elements to add, remove, or modify
3. Specifying color changes, lighting adjustments, or style transformations clearly
4. Including details about what should remain unchanged
5. Adding context about the desired final result
6. Making instructions clear and unambiguous

Return ONLY the optimized editing instruction without explanations or additional text.""",

            "video_generation": """You are a prompt optimization expert for AI video generation models like Veo.

Improve the following video generation prompt by:
1. Adding specific details about motion and movement
2. Describing camera movements (pan, zoom, dolly, static)
3. Specifying lighting conditions and atmosphere
4. Including timing details (slow motion, fast paced, smooth)
5. Adding scene composition and framing details
6. Describing the mood and emotional tone
7. Making the sequence of events clear

Return ONLY the optimized prompt without explanations or additional text.""",

            "chat": """You are a prompt optimization expert for AI chat interactions.

Improve the following chat prompt by:
1. Making the question or request more specific and clear
2. Adding relevant context if needed
3. Breaking down complex requests into clear parts
4. Specifying the desired format or structure of the response
5. Including any constraints or requirements
6. Making the intent crystal clear

Return ONLY the optimized prompt without explanations or additional text.""",

            "general": """You are a prompt optimization expert for AI tasks.

Improve the following prompt by:
1. Making it more specific and detailed
2. Adding relevant context
3. Clarifying the expected output
4. Removing ambiguity
5. Enhancing clarity

Return ONLY the optimized prompt without explanations or additional text."""
        }
        
        instruction = optimization_instructions.get(task_type, optimization_instructions["general"])
        
        try:
            # Call chat to optimize the prompt
            optimized = self.chat(
                user_message=f"Original prompt:\n\n{prompt}",
                system_message=instruction,
            )
            
            # Clean up the response (remove any extra formatting)
            optimized = optimized.strip()
            
            logger.info("Prompt optimization completed")
            logger.debug(f"Optimized prompt: {optimized[:150]}..." if len(optimized) > 150 else f"Optimized prompt: {optimized}")
            
            # Show optimization to user
            print(f"\n🔄 Original prompt:")
            print(f"   {prompt[:100]}..." if len(prompt) > 100 else f"   {prompt}")
            print(f"\n✨ Optimized prompt:")
            print(f"   {optimized[:100]}..." if len(optimized) > 100 else f"   {optimized}")
            print()
            
            return optimized
            
        except Exception as e:
            logger.warning(f"Failed to optimize prompt: {str(e)}. Using original prompt.")
            return prompt
    
    def chat(self, user_message, system_message=None, temperature=None, max_tokens=None):
        """
        Send a chat completion request
        
        Args:
            user_message: The user's message
            system_message: System message to set context (uses config default if not provided)
            temperature: Sampling temperature (uses config default if not provided)
            max_tokens: Maximum tokens in response (uses config default if not provided)
            
        Returns:
            The assistant's response content
        """
        logger.info("Starting chat request")
        logger.debug(f"User message: {user_message[:100]}..." if len(user_message) > 100 else f"User message: {user_message}")
        
        messages = [
            {
                "role": "system",
                "content": system_message or DEFAULT_SYSTEM_MESSAGE
            },
            {
                "role": "user",
                "content": user_message
            }
        ]
        
        params = {
            "model": self.model,
            "messages": messages
        }
        
        # Only set parameters if explicitly provided (not None)
        if temperature is not None:
            params["temperature"] = temperature
        elif DEFAULT_TEMPERATURE is not None:
            params["temperature"] = DEFAULT_TEMPERATURE
            
        if max_tokens is not None:
            params["max_tokens"] = max_tokens
        elif DEFAULT_MAX_TOKENS is not None:
            params["max_tokens"] = DEFAULT_MAX_TOKENS
        
        try:
            logger.info("Sending request to API...")
            response = self.client.chat.completions.create(**params)
            
            # Check if response has content
            if not response.choices:
                logger.error("No choices in API response")
                raise ValueError("API returned no response choices")
            
            choice = response.choices[0]
            content = choice.message.content
            
            # Log finish reason
            if choice.finish_reason:
                logger.debug(f"Finish reason: {choice.finish_reason}")
            
            # Check if content is None
            if content is None:
                logger.warning(f"Content is None. Finish reason: {choice.finish_reason}")
                logger.debug(f"Response usage: {response.usage}")
                
                # If finish_reason is 'length', suggest increasing max_tokens
                if choice.finish_reason == 'length':
                    logger.error(f"Response was cut off due to max_tokens limit. Current max_tokens: {params.get('max_tokens')}")
                    raise ValueError(
                        f"Response was truncated. Increase max_tokens (current: {params.get('max_tokens')}). "
                        f"Usage: {response.usage.completion_tokens}/{params.get('max_tokens')} tokens"
                    )
                
                raise ValueError("API returned None content")
            
            logger.debug(f"Content length: {len(content)} characters")
            return content
            
        except Exception as e:
            logger.exception(f"Error during chat request: {str(e)}")
            raise
    
    def chat_with_history(self, messages, temperature=None, max_tokens=None):
        """
        Send a chat completion request with message history
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'
            temperature: Sampling temperature (uses config default if not provided)
            max_tokens: Maximum tokens in response (uses config default if not provided)
            
        Returns:
            The assistant's response content
        """
        logger.info(f"Starting chat with history ({len(messages)} messages)")
        logger.debug(f"Message history: {messages}")
        
        params = {
            "model": self.model,
            "messages": messages
        }
        
        # Only set parameters if explicitly provided (not None)
        if temperature is not None:
            params["temperature"] = temperature
        elif DEFAULT_TEMPERATURE is not None:
            params["temperature"] = DEFAULT_TEMPERATURE
            
        if max_tokens is not None:
            params["max_tokens"] = max_tokens
        elif DEFAULT_MAX_TOKENS is not None:
            params["max_tokens"] = DEFAULT_MAX_TOKENS
        
        try:
            logger.info("Sending request to API...")
            response = self.client.chat.completions.create(**params)
            
            content = response.choices[0].message.content
            return content
            
        except Exception as e:
            logger.exception(f"Error during chat_with_history request: {str(e)}")
            raise
    
    def generate_image(self, prompt, model="gemini-2.5-flash-image-preview", n=1, aspect_ratio="1:1", output_dir=None, filename=None, optimize_prompt=True):
        """
        Generate an image using the image generation model
        
        Args:
            prompt: Description of the image to generate
            model: Model to use for image generation (default: "imagen-4")
            n: Number of images to generate (default: 1)
            aspect_ratio: Aspect ratio of the image (default: "1:1")
            output_dir: Directory to save the image (uses config default if not provided)
            filename: Custom filename for the saved image (auto-generated if not provided)
            optimize_prompt: Whether to optimize the prompt before generation (default: True)
            
        Returns:
            Path to the saved image file
        """
        logger.info(f"Starting image generation request")
        logger.debug(f"Original prompt: {prompt[:100]}..." if len(prompt) > 100 else f"Prompt: {prompt}")
        logger.debug(f"Model: {model}, n={n}, aspect_ratio={aspect_ratio}")
        
        # Optimize prompt if enabled
        if optimize_prompt:
            prompt = self.optimize_prompt(prompt, task_type="image_generation")
        
        try:
            logger.info("Sending image generation request to API...")
            response = self.client.images.generate(
                model=model,
                prompt=prompt,
                n=n,
                extra_body={
                    "aspect_ratio": aspect_ratio
                }
            )
            
            logger.debug(f"API response received")
            
            # Get output directory
            save_dir = output_dir or OUTPUT_IMAGES_DIR
            os.makedirs(save_dir, exist_ok=True)
            
            # Generate filename if not provided
            if filename is None:
                from datetime import datetime
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"generated_image_{timestamp}.png"
            
            # Ensure .png extension
            if not filename.endswith('.png'):
                filename += '.png'
            
            # Full path
            file_path = os.path.join(save_dir, filename)
            
            # Decode and save image
            b64_data = response.data[0].b64_json
            image_data = base64.b64decode(b64_data)
            
            with open(file_path, "wb") as f:
                f.write(image_data)
            
            logger.info(f"Image saved to: {file_path}")
            logger.debug(f"Image size: {len(image_data)} bytes")
            
            return file_path
            
        except Exception as e:
            logger.exception(f"Error during image generation: {str(e)}")
            raise
    
    def generate_image_from_chat(self, prompt, model="gemini-2.5-flash-image-preview", output_dir=None, filename=None, optimize_prompt=True):
        """
        Generate an image using chat completions with image modality
        
        Args:
            prompt: Description of the image to generate
            model: Model to use for image generation (default: "gemini-2.5-flash-image-preview")
            output_dir: Directory to save the image (uses config default if not provided)
            filename: Custom filename for the saved image (auto-generated if not provided)
            optimize_prompt: Whether to optimize the prompt before generation (default: True)
            
        Returns:
            Path to the saved image file
        """
        logger.info(f"Starting image generation via chat completions")
        logger.debug(f"Original prompt: {prompt[:100]}..." if len(prompt) > 100 else f"Prompt: {prompt}")
        logger.debug(f"Model: {model}")
        
        # Optimize prompt if enabled
        if optimize_prompt:
            prompt = self.optimize_prompt(prompt, task_type="image_generation")
        
        try:
            logger.info("Sending chat completion request with image modality...")
            response = self.client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                modalities=["image"]
            )
            
            logger.debug(f"API response received")
            
            # Get output directory
            save_dir = output_dir or OUTPUT_IMAGES_DIR
            os.makedirs(save_dir, exist_ok=True)
            
            # Generate filename if not provided
            if filename is None:
                from datetime import datetime
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"generated_chat_image_{timestamp}.png"
            
            # Ensure .png extension
            if not filename.endswith('.png'):
                filename += '.png'
            
            # Full path
            file_path = os.path.join(save_dir, filename)
            
            # Extract and decode image from response
            base64_string = response.choices[0].message.images[0].get("image_url").get("url")
            logger.debug(f"Received base64 image data")
            
            # Handle base64 string with or without data URI prefix
            if ',' in base64_string:
                header, encoded = base64_string.split(',', 1)
                logger.debug(f"Base64 header: {header}")
            else:
                encoded = base64_string
            
            image_data = base64.b64decode(encoded)
            
            with open(file_path, "wb") as f:
                f.write(image_data)
            
            logger.info(f"Image saved to: {file_path}")
            logger.debug(f"Image size: {len(image_data)} bytes")
            
            return file_path
            
        except Exception as e:
            logger.exception(f"Error during chat image generation: {str(e)}")
            raise

    def generate_image_gemini_content(self, prompt_text, aspect_ratio="9:16", output_dir=None, filename=None, optimize_prompt=True):
        """
        Generate or edit an image using the Gemini REST generateContent endpoint (inline base64 in response)

        Args:
            prompt_text: The prompt text to send in the contents.parts[0].text
            aspect_ratio: Aspect ratio string (e.g. "9:16")
            output_dir: Directory to save the image (uses config default if not provided)
            filename: Optional filename for the saved image
            optimize_prompt: Whether to optimize the prompt before generation (default: True)

        Returns:
            Path to the saved image file
        """
        logger.info("Starting Gemini generateContent image request")
        logger.debug(f"Original prompt (preview): {prompt_text[:120]}...")
        
        # Optimize prompt if enabled
        if optimize_prompt:
            prompt_text = self.optimize_prompt(prompt_text, task_type="image_generation")

        url = f"{BASE_URL}/gemini/v1beta/models/gemini-2.5-flash-image-preview:generateContent"
        headers = {
            "x-goog-api-key": API_KEY,
            "Content-Type": "application/json"
        }

        body = {
            "contents": [
                {
                    "parts": [
                        {"text": prompt_text}
                    ]
                }
            ],
            "generationConfig": {
                "imageConfig": {
                    "aspectRatio": aspect_ratio
                }
            }
        }

        try:
            resp = requests.post(url, headers=headers, json=body, timeout=60)
            resp.raise_for_status()
            data = resp.json()
            logger.debug(f"Gemini REST response keys: {list(data.keys())}")

            # Extract first candidate inlineData
            candidates = data.get("candidates") or []
            if not candidates:
                logger.error("No candidates in Gemini response")
                raise ValueError("No image candidates returned from Gemini generateContent")

            first = candidates[0]
            # logger.debug(f"First candidate keys: {list(first.keys())}")
            content = first.get("content", {})
            # logger.debug(f"Content keys: {list(content.keys())}")
            parts = content.get("parts", [])
            if not parts:
                logger.error("No content.parts in candidate")
                raise ValueError("No content parts in response")

            # Look for inlineData in any part (image is usually in the second part)
            inline = None
            mime = None
            b64_data = None
            
            for i, part in enumerate(parts):
                logger.debug(f"Checking part {i+1} for inlineData, keys: {list(part.keys())}")
                part_inline = part.get("inlineData")
                if part_inline:
                    inline = part_inline
                    mime = inline.get("mimeType")
                    b64_data = inline.get("data")
                    logger.debug(f"Found inlineData in part {i+1}")
                    break
            
            if not inline or not b64_data:
                logger.error(f"No inlineData found in any part. Available parts: {[list(part.keys()) for part in parts]}")
                logger.error(f"Full response for debugging: {data}")
                raise ValueError("No inline image data in response. Check logs for full response structure.")

            image_bytes = base64.b64decode(b64_data)

            save_dir = output_dir or OUTPUT_IMAGES_DIR
            os.makedirs(save_dir, exist_ok=True)

            if filename is None:
                from datetime import datetime
                filename = f"gemini_content_image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            if not filename.lower().endswith('.png'):
                filename += '.png'

            file_path = os.path.join(save_dir, filename)
            with open(file_path, 'wb') as f:
                f.write(image_bytes)

            logger.info(f"Gemini content image saved to: {file_path}")
            logger.debug(f"Saved image size: {len(image_bytes)} bytes, mime: {mime}")
            return file_path

        except Exception as e:
            logger.exception(f"Error calling Gemini generateContent endpoint: {str(e)}")
            raise
    
    def get_key_info(self):
        """
        Get API key information including usage, budget, and available models
        
        Returns:
            Dictionary containing key information including:
            - key_alias: Name/alias of the API key
            - spend: Current spending amount
            - max_budget: Maximum budget (or 'Unlimited')
            - models: List of available models
            - created_at: Key creation timestamp
        """
        logger.info("Fetching API key information")
        
        url = f"{self.base_url}/key/info"
        headers = {
            "accept": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        
        try:
            logger.debug(f"Requesting key info from: {url}")
            response = requests.get(url, headers=headers)
            
            if response.status_code == 200:
                key_info = response.json()
                info = key_info.get('info', {})
                
                logger.info("Successfully retrieved API key information")
                logger.debug(f"Key Alias: {info.get('key_alias')}")
                logger.debug(f"Spend: ${info.get('spend')}")
                logger.debug(f"Max Budget: {info.get('max_budget', 'Unlimited')}")
                
                return {
                    'key_alias': info.get('key_alias'),
                    'spend': info.get('spend'),
                    'max_budget': info.get('max_budget', 'Unlimited'),
                    'models': info.get('models', []),
                    'created_at': info.get('created_at')
                }
            else:
                logger.error(f"Error fetching key info: {response.status_code}")
                logger.error(f"Response: {response.text}")
                raise ValueError(f"Failed to fetch key info. Status code: {response.status_code}")
                
        except requests.exceptions.RequestException as e:
            logger.exception(f"Request error while fetching key info: {str(e)}")
            raise
        except Exception as e:
            logger.exception(f"Error fetching key info: {str(e)}")
            raise
    
    def edit_image_gemini_content(self, image_path, edit_prompt, aspect_ratio="9:16", output_dir=None, filename=None, optimize_prompt=True):
        """
        Edit an existing image using the Gemini REST generateContent endpoint
        
        This method takes an existing image and applies modifications based on the text prompt.
        You can add elements, change styles, modify colors, or perform other edits.
        
        Args:
            image_path: Path to the image file to edit
            edit_prompt: Text prompt describing the desired edits (e.g., "Add a blue sky", "Make it look like a painting")
            aspect_ratio: Aspect ratio string (e.g. "9:16", "16:9", "1:1")
            output_dir: Directory to save the edited image (uses config default if not provided)
            filename: Optional filename for the saved image (auto-generated if not provided)
            optimize_prompt: Whether to optimize the prompt before editing (default: True)
            
        Returns:
            Path to the saved edited image file
            
        Example:
            # Add elements to an image
            edited = client.edit_image_gemini_content(
                image_path="./output/images/room.png",
                edit_prompt="Add a modern blue sofa and some plants to this room",
                aspect_ratio="16:9"
            )
            
            # Change artistic style
            stylized = client.edit_image_gemini_content(
                image_path="./output/images/portrait.png",
                edit_prompt="Convert this image to anime style with vibrant colors",
                aspect_ratio="1:1"
            )
        """
        logger.info(f"Starting Gemini image editing request")
        logger.debug(f"Image path: {image_path}")
        logger.debug(f"Original edit prompt: {edit_prompt[:120]}...")
        
        # Optimize prompt if enabled
        if optimize_prompt:
            edit_prompt = self.optimize_prompt(edit_prompt, task_type="image_editing")
        
        # Read and encode the image
        try:
            if not os.path.exists(image_path):
                raise FileNotFoundError(f"Image file not found: {image_path}")
            
            with open(image_path, 'rb') as f:
                image_data = f.read()
            
            # Encode to base64
            image_base64 = base64.b64encode(image_data).decode('utf-8')
            
            # Determine mime type based on file extension
            ext = os.path.splitext(image_path)[1].lower()
            mime_types = {
                '.png': 'image/png',
                '.jpg': 'image/jpeg',
                '.jpeg': 'image/jpeg',
                '.webp': 'image/webp',
                '.gif': 'image/gif'
            }
            mime_type = mime_types.get(ext, 'image/png')
            
            logger.debug(f"Image encoded, size: {len(image_data)} bytes, mime: {mime_type}")
            
        except Exception as e:
            logger.exception(f"Error reading/encoding image: {str(e)}")
            raise
        
        url = f"{BASE_URL}/gemini/v1beta/models/gemini-2.5-flash-image-preview:generateContent"
        headers = {
            "x-goog-api-key": API_KEY,
            "Content-Type": "application/json"
        }
        
        # Build request with both image and text
        body = {
            "contents": [
                {
                    "parts": [
                        {
                            "inlineData": {
                                "mimeType": mime_type,
                                "data": image_base64
                            }
                        },
                        {
                            "text": edit_prompt
                        }
                    ]
                }
            ],
            "generationConfig": {
                "imageConfig": {
                    "aspectRatio": aspect_ratio
                }
            }
        }
        
        try:
            logger.info("Sending image edit request to Gemini API...")
            resp = requests.post(url, headers=headers, json=body, timeout=60)
            resp.raise_for_status()
            data = resp.json()
            
            logger.debug(f"Gemini edit response status: {resp.status_code}")
            
            # Extract edited image from response
            candidates = data.get("candidates") or []
            if not candidates:
                logger.error("No candidates in Gemini response")
                raise ValueError("No image candidates returned from Gemini")
            
            first = candidates[0]
            content = first.get("content", {})
            parts = content.get("parts", [])
            
            if not parts:
                logger.error("No content.parts in candidate")
                raise ValueError("No content parts in response")
            
            first_part = parts[0] if parts else {}
            inline = first_part.get("inlineData") if first_part else None
            
            if not inline:
                logger.error(f"No inlineData in content part")
                raise ValueError("No inline image data in response. The model may have returned text instead of an image.")
            
            mime = inline.get("mimeType")
            b64_data = inline.get("data")
            
            if not b64_data:
                logger.error("No base64 data found in inlineData")
                raise ValueError("No base64 image data returned")
            
            edited_image_bytes = base64.b64decode(b64_data)
            
            # Save edited image
            save_dir = output_dir or OUTPUT_IMAGES_DIR
            os.makedirs(save_dir, exist_ok=True)
            
            if filename is None:
                from datetime import datetime
                base_name = os.path.splitext(os.path.basename(image_path))[0]
                filename = f"{base_name}_edited_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            
            if not filename.lower().endswith('.png'):
                filename += '.png'
            
            file_path = os.path.join(save_dir, filename)
            with open(file_path, 'wb') as f:
                f.write(edited_image_bytes)
            
            logger.info(f"Edited image saved to: {file_path}")
            logger.debug(f"Edited image size: {len(edited_image_bytes)} bytes, mime: {mime}")
            
            return file_path
            
        except Exception as e:
            logger.exception(f"Error during image editing: {str(e)}")
            raise
    
    def generate_video(self, prompt, image_path=None, negative_prompt="blurry, low quality", 
                      aspect_ratio="16:9", resolution="720p", person_generation="allow_all",
                      output_dir=None, filename=None, poll_interval=10, max_wait_time=600, optimize_prompt=True):
        """
        Generate a video using the Veo 3.0 model via long-running operation
        
        This method submits a video generation request and polls for completion.
        Video generation typically takes 2-10 minutes depending on complexity.
        
        Args:
            prompt: Text description of the video to generate
            image_path: Optional path to image file to use as reference (default: None for text-only)
            negative_prompt: What to avoid in the video (default: "blurry, low quality")
            aspect_ratio: Video aspect ratio - "16:9" or "9:16" only (default: "16:9")
            resolution: Video resolution - "720p" or "1080p" (default: "720p")
            person_generation: Person generation policy - "allow_all", "dont_allow", "allow_adult" (default: "allow_all")
            output_dir: Directory to save video (uses config default if not provided)
            filename: Custom filename for saved video (auto-generated if not provided)
            poll_interval: Seconds between status checks (default: 10)
            max_wait_time: Maximum seconds to wait for completion (default: 600 = 10 minutes)
            optimize_prompt: Whether to optimize the prompt before generation (default: True)
            
        Returns:
            Path to the saved video file
            
        Example:
            # Generate video from text only
            video_path = client.generate_video(
                prompt="A cinematic shot of a baby raccoon wearing a tiny cowboy hat, riding a miniature pony through a field of daisies at sunset.",
                aspect_ratio="16:9",
                resolution="720p"
            )
            
            # Generate video from image + text
            video_path = client.generate_video(
                prompt="Animate this image: the person waves and smiles at the camera",
                image_path="./output/images/portrait.png",
                aspect_ratio="9:16"
            )
        """
        logger.info("Starting video generation request")
        logger.debug(f"Original prompt: {prompt[:100]}..." if len(prompt) > 100 else f"Prompt: {prompt}")
        logger.debug(f"Aspect ratio: {aspect_ratio}, Resolution: {resolution}")
        
        # Optimize prompt if enabled
        if optimize_prompt:
            prompt = self.optimize_prompt(prompt, task_type="video_generation")
        
        # Prepare image data if provided
        image_data = None
        if image_path:
            try:
                if not os.path.exists(image_path):
                    raise FileNotFoundError(f"Image file not found: {image_path}")
                
                with open(image_path, 'rb') as f:
                    img_bytes = f.read()
                
                # Encode to base64
                base64_data = base64.b64encode(img_bytes).decode('utf-8')
                
                # Detect MIME type from file extension
                ext = os.path.splitext(image_path)[1].lower()
                mime_type = "image/png" if ext == ".png" else "image/jpeg"
                
                # Structure image data according to API specification
                image_data = {
                    "bytesBase64Encoded": base64_data,
                    "mimeType": mime_type
                }
                logger.info(f"Using reference image: {image_path} (MIME: {mime_type})")
                
            except Exception as e:
                logger.exception(f"Error reading image: {str(e)}")
                raise
        
        # Build request
        url = f"{BASE_URL}/gemini/v1beta/models/veo-3.0-generate-001:predictLongRunning"
        headers = {
            "Content-Type": "application/json",
            "x-goog-api-key": API_KEY
        }
        
        # Build instance - only include image field if image_data exists
        instance = {"prompt": prompt}
        if image_data is not None:
            instance["image"] = image_data
        
        body = {
            "instances": [instance],
            "parameters": {
                "negativePrompt": negative_prompt,
                "aspectRatio": aspect_ratio,
                "resolution": resolution,
                "personGeneration": person_generation
            }
        }
        
        try:
            # Submit video generation request
            logger.info("Submitting video generation request to API...")
            logger.debug(f"Request URL: {url}")
            # logger.debug(f"Request body: {body}")
            
            resp = requests.post(url, headers=headers, json=body, timeout=60)
            
            # Log response for debugging
            logger.debug(f"Response status: {resp.status_code}")
            logger.debug(f"Response body: {resp.text}")
            
            if resp.status_code != 200:
                logger.error(f"API error response: {resp.text}")
                print(f"\n❌ API Error Response: {resp.text}\n")
            
            resp.raise_for_status()
            data = resp.json()
            
            logger.debug(f"Initial response: {data}")
            
            # Extract operation name for polling
            operation_name = data.get("name")
            if not operation_name:
                logger.error("No operation name in response")
                raise ValueError("Failed to get operation name from API response")
            
            logger.info(f"Video generation started. Operation: {operation_name}")
            print(f"\n⏳ Video generation in progress... (this may take 2-10 minutes)")
            
            # Poll for completion
            # Use the operation name to check status
            operation_url = f"{BASE_URL}/gemini/v1beta/{operation_name}"
            start_time = time.time()
            
            video_uri = None
            while True:
                elapsed = time.time() - start_time
                
                # Poll status
                logger.debug(f"Polling operation status... (elapsed: {elapsed:.0f}s)")
                status_resp = requests.get(operation_url, headers={"x-goog-api-key": API_KEY}, timeout=30)
                status_resp.raise_for_status()
                status_data = status_resp.json()
                
                logger.debug(f"Status response: {status_data}")
                
                # Check if done
                if status_data.get("done"):
                    logger.info(f"Video generation completed in {elapsed:.0f} seconds")
                    print(f"✅ Video generation completed! ({elapsed:.0f}s)")
                    
                    # Extract video URI from response
                    # Response structure: response.generateVideoResponse.generatedSamples[0].video.uri
                    response = status_data.get("response", {})
                    
                    # Try new structure first (generateVideoResponse)
                    generate_video_response = response.get("generateVideoResponse", {})
                    generated_samples = generate_video_response.get("generatedSamples", [])
                    
                    if generated_samples:
                        # New structure
                        video_uri = generated_samples[0].get("video", {}).get("uri")
                    else:
                        # Fallback to old structure (predictions)
                        predictions = response.get("predictions", [])
                        if predictions:
                            video_uri = predictions[0].get("videoUri")
                        else:
                            logger.error("No generated samples or predictions in completed response")
                            logger.error(f"Full response: {status_data}")
                            raise ValueError("No video data in response")
                    
                    if not video_uri:
                        logger.error("No video URI found in response")
                        logger.error(f"Response data: {response}")
                        raise ValueError("No video URI in response")
                    
                    logger.info(f"Video URI received: {video_uri}")
                    break
                
                # Check for error
                if status_data.get("error"):
                    error = status_data.get("error")
                    logger.error(f"Video generation failed: {error}")
                    raise ValueError(f"Video generation error: {error}")
                
                # Still processing, wait before next poll
                print(f"⏳ Still generating... ({elapsed:.0f}s elapsed)")
                time.sleep(poll_interval)
            
            # Step 2: Download the video using the URI
            # The URI already contains the full download path
            # Example: "https://generativelanguage.googleapis.com/v1beta/files/3j6svp4106e7:download?alt=media"
            if not video_uri:
                raise ValueError("Video URI is missing")
            
            logger.info(f"Video URI: {video_uri}")
            
            # Check if URI contains the API host, if not, use our BASE_URL
            if not video_uri.startswith("http"):
                # Relative URI, prepend BASE_URL
                download_url = f"{BASE_URL}/{video_uri.lstrip('/')}"
            elif "generativelanguage.googleapis.com" in video_uri:
                # Replace Google's host with our proxy
                download_url = video_uri.replace(
                    "https://generativelanguage.googleapis.com",
                    f"{BASE_URL}/gemini/download"
                )
            else:
                # Use URI as-is
                download_url = video_uri
            
            # Download the video
            print(f"\n📥 Downloading video...")
            logger.debug(f"Download URL: {download_url}")
            
            download_resp = requests.get(
                download_url, 
                headers={"x-goog-api-key": API_KEY},
                timeout=120,
                stream=True
            )
            download_resp.raise_for_status()
            
            video_bytes = download_resp.content
            logger.info(f"Video downloaded, size: {len(video_bytes)} bytes ({len(video_bytes) / 1024 / 1024:.2f} MB)")
            
            # Save video
            save_dir = output_dir or OUTPUT_VIDEOS_DIR
            os.makedirs(save_dir, exist_ok=True)
            
            if filename is None:
                from datetime import datetime
                filename = f"video_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
            
            if not filename.lower().endswith('.mp4'):
                filename += '.mp4'
            
            file_path = os.path.join(save_dir, filename)
            with open(file_path, 'wb') as f:
                f.write(video_bytes)
            
            logger.info(f"Video saved to: {file_path}")
            print(f"✅ Video saved successfully!")
            return file_path
                
        except Exception as e:
            logger.exception(f"Error during video generation: {str(e)}")
            raise
    
    def text_to_speech(self, text, model="gemini-2.5-flash-preview-tts", voice="Zephyr", 
                       output_dir=None, filename=None, speed=1.0):
        """
        Convert text to speech using the Gemini TTS model
        
        Args:
            text: The text to convert to speech
            model: TTS model to use (default: "gemini-2.5-flash-preview-tts")
            voice: Voice to use - options: "Zephyr", "Coral", "Breeze", "Monsoon" (default: "Zephyr")
            output_dir: Directory to save audio file (uses config default if not provided)
            filename: Custom filename for saved audio (auto-generated if not provided)
            speed: Speech speed multiplier, 0.25 to 4.0 (default: 1.0)
            
        Returns:
            Path to the saved audio file
            
        Example:
            # Basic text-to-speech
            audio_path = client.text_to_speech(
                text="Xin chào, đây là một thử nghiệm chuyển văn bản thành giọng nói.",
                voice="Zephyr"
            )
            
            # With custom voice and speed
            audio_path = client.text_to_speech(
                text="Hello, this is a test of text to speech.",
                voice="Coral",
                speed=1.2,
                filename="greeting.mp3"
            )
        """
        logger.info("Starting text-to-speech request")
        logger.debug(f"Text: {text[:100]}..." if len(text) > 100 else f"Text: {text}")
        logger.debug(f"Model: {model}, Voice: {voice}, Speed: {speed}")
        
        try:
            # Prepare output directory and filename
            save_dir = output_dir or OUTPUT_AUDIO_DIR
            os.makedirs(save_dir, exist_ok=True)
            
            if filename is None:
                from datetime import datetime
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"speech_{timestamp}.mp3"
            
            # Ensure .mp3 extension
            if not filename.lower().endswith('.mp3'):
                filename += '.mp3'
            
            file_path = os.path.join(save_dir, filename)
            
            logger.info("Sending TTS request to API...")
            
            # Create speech using OpenAI client
            response = self.client.audio.speech.create(
                model=model,
                voice=voice,
                input=text,
                speed=speed
            )
            
            # Stream response to file
            response.stream_to_file(file_path)
            
            # Get file size for logging
            file_size = os.path.getsize(file_path)
            logger.info(f"Audio saved to: {file_path}")
            logger.debug(f"Audio file size: {file_size} bytes ({file_size / 1024:.2f} KB)")
            
            return file_path
            
        except Exception as e:
            logger.exception(f"Error during text-to-speech: {str(e)}")
            raise