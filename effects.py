import subprocess
import shutil
import imageio_ffmpeg

def get_ffmpeg():
    return shutil.which("ffmpeg") or imageio_ffmpeg.get_ffmpeg_exe()

def apply_shake_flash(input_video, output_video):
    ffmpeg_exe = get_ffmpeg()
    vf = (
        "crop=in_w*0.9:in_h*0.9:(in_w-out_w)/2+15*sin(n*1.5):(in_h-out_h)/2+15*cos(n*1.5),"
        "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
        "eq=brightness='if(lt(mod(t,1),0.15), 0.35*(1-mod(t,1)/0.15), 0)'"
    )
    cmd = [ffmpeg_exe, "-y", "-i", input_video, "-vf", vf, "-c:a", "copy", output_video]
    subprocess.run(cmd, check=True)

def apply_zoom_pulse(input_video, output_video):
    ffmpeg_exe = get_ffmpeg()
    vf = (
        "zoompan=z='1+0.15*abs(sin(on/8))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30"
    )
    cmd = [ffmpeg_exe, "-y", "-i", input_video, "-vf", vf, "-c:a", "copy", output_video]
    subprocess.run(cmd, check=True)
