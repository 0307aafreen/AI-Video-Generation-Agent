from moviepy.editor import ImageClip

def create_video(image_path):

    clip = ImageClip(image_path, duration=5)

    output_path = "outputs/videos/final_video.mp4"

    clip.write_videofile(output_path, fps=24)

    return output_path