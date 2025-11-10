#!/usr/bin/env python3
"""
Video Generator for "Crocodile and Monkey" Story
Creates an animated video with narration and visual scenes.
"""

import os
from moviepy import (
    ImageClip, AudioFileClip, concatenate_videoclips, 
    CompositeVideoClip, TextClip
)
from PIL import Image, ImageDraw, ImageFont
from gtts import gTTS
import tempfile

# Story scenes with narration and visual descriptions
SCENES = [
    {
        "title": "The Friendship",
        "narration": "Once upon a time, there lived a gentle crocodile and on the nearby tree lived a very smart monkey. They were very good friends.",
        "description": "Every day, the monkey would pluck some juicy apples for the crocodile. In the afternoon, the crocodile would swim to the center of the pond and pick some fishes for the monkey.",
        "bg_color": (135, 206, 235),  # Sky blue
        "duration": 8
    },
    {
        "title": "The Wife's Greed",
        "narration": "One day, the crocodile told her wife about his friend. She felt greedy and wanted to eat the monkey.",
        "description": "She asked him to invite the monkey for lunch at their place where she would kill the monkey and eat his heart. The crocodile became very sad.",
        "bg_color": (169, 169, 169),  # Dark gray
        "duration": 8
    },
    {
        "title": "The Promise",
        "narration": "Finally, he promised her to bring the monkey tomorrow.",
        "description": "The crocodile was torn between his friendship and his wife's demands.",
        "bg_color": (105, 105, 105),  # Dim gray
        "duration": 4
    },
    {
        "title": "The Ride",
        "narration": "The next day, the crocodile asked the monkey for a ride. He quickly sat on the crocodile's back.",
        "description": "The crocodile told him that he had promised his wife that he would bring him as her lunch.",
        "bg_color": (70, 130, 180),  # Steel blue
        "duration": 7
    },
    {
        "title": "The Clever Trick",
        "narration": "The clever monkey told the crocodile that he left his heart with the apples on the tree.",
        "description": "The monkey used his intelligence to save himself from danger.",
        "bg_color": (255, 215, 0),  # Gold
        "duration": 6
    },
    {
        "title": "The Escape",
        "narration": "The kind crocodile swam back to the tree. As they came back, the monkey jumped off the crocodile's back and went into the jungle leaving the poor crocodile behind.",
        "description": "The monkey's cleverness saved his life, and he escaped to safety.",
        "bg_color": (34, 139, 34),  # Forest green
        "duration": 8
    }
]

def create_scene_image(scene, width=1280, height=720):
    """Create a visual scene with title and description."""
    # Create image with background color
    img = Image.new('RGB', (width, height), scene['bg_color'])
    draw = ImageDraw.Draw(img)
    
    # Try to use a default font, fallback to basic if not available
    try:
        title_font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 60)
        text_font = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans.ttf", 32)
    except:
        title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
    
    # Draw title
    title = scene['title']
    title_bbox = draw.textbbox((0, 0), title, font=title_font)
    title_width = title_bbox[2] - title_bbox[0]
    title_x = (width - title_width) // 2
    
    # Add shadow for title
    draw.text((title_x + 3, 83), title, fill=(0, 0, 0), font=title_font)
    draw.text((title_x, 80), title, fill=(255, 255, 255), font=title_font)
    
    # Draw description with word wrapping
    description = scene['description']
    words = description.split()
    lines = []
    current_line = []
    
    for word in words:
        test_line = ' '.join(current_line + [word])
        test_bbox = draw.textbbox((0, 0), test_line, font=text_font)
        test_width = test_bbox[2] - test_bbox[0]
        
        if test_width <= width - 100:
            current_line.append(word)
        else:
            if current_line:
                lines.append(' '.join(current_line))
            current_line = [word]
    
    if current_line:
        lines.append(' '.join(current_line))
    
    # Draw wrapped text
    y_offset = 250
    for line in lines:
        line_bbox = draw.textbbox((0, 0), line, font=text_font)
        line_width = line_bbox[2] - line_bbox[0]
        line_x = (width - line_width) // 2
        
        # Add shadow
        draw.text((line_x + 2, y_offset + 2), line, fill=(0, 0, 0), font=text_font)
        draw.text((line_x, y_offset), line, fill=(255, 255, 255), font=text_font)
        y_offset += 50
    
    # Add decorative elements
    # Draw a border
    border_width = 10
    draw.rectangle(
        [(border_width, border_width), (width - border_width, height - border_width)],
        outline=(255, 255, 255),
        width=5
    )
    
    return img

def create_audio(text, filename):
    """Generate audio narration from text using gTTS."""
    tts = gTTS(text=text, lang='en', slow=False)
    tts.save(filename)
    return filename

def create_video():
    """Create the complete video with all scenes."""
    print("🎬 Starting video creation for 'Crocodile and Monkey' story...")
    
    temp_dir = tempfile.mkdtemp()
    video_clips = []
    
    try:
        for i, scene in enumerate(SCENES):
            print(f"\n📹 Creating scene {i+1}/{len(SCENES)}: {scene['title']}")
            
            # Create image for scene
            print("  - Generating visual...")
            img = create_scene_image(scene)
            img_path = os.path.join(temp_dir, f"scene_{i}.png")
            img.save(img_path)
            
            # Create audio narration
            print("  - Generating narration...")
            audio_path = os.path.join(temp_dir, f"narration_{i}.mp3")
            create_audio(scene['narration'], audio_path)
            
            # Create video clip
            print("  - Combining visual and audio...")
            audio_clip = AudioFileClip(audio_path)
            duration = max(scene['duration'], audio_clip.duration)
            
            image_clip = ImageClip(img_path, duration=duration)
            video_clip = image_clip.with_audio(audio_clip)
            
            video_clips.append(video_clip)
            print(f"  ✓ Scene {i+1} complete (duration: {duration:.1f}s)")
        
        # Concatenate all clips
        print("\n🎞️  Combining all scenes...")
        final_video = concatenate_videoclips(video_clips, method="compose")
        
        # Write final video
        output_file = "crocodile_monkey_story.mp4"
        print(f"\n💾 Writing video to {output_file}...")
        final_video.write_videofile(
            output_file,
            fps=24,
            codec='libx264',
            audio_codec='aac',
            temp_audiofile=os.path.join(temp_dir, 'temp-audio.m4a'),
            remove_temp=True
        )
        
        print(f"\n✅ Video created successfully: {output_file}")
        print(f"📊 Total duration: {final_video.duration:.1f} seconds")
        print(f"📁 File size: {os.path.getsize(output_file) / (1024*1024):.2f} MB")
        
        # Clean up
        final_video.close()
        for clip in video_clips:
            clip.close()
        
    except Exception as e:
        print(f"\n❌ Error creating video: {e}")
        raise
    finally:
        # Clean up temp files
        import shutil
        try:
            shutil.rmtree(temp_dir)
        except:
            pass

if __name__ == "__main__":
    create_video()
