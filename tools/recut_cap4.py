from PIL import Image, ImageDraw, ImageFont
import subprocess
FB="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
def pill(name,text,size,fg,bg,cy,padx=44,pady=22,border=None,cx=540):
    f=ImageFont.truetype(FB,size)
    d=ImageDraw.Draw(Image.new("RGBA",(10,10)))
    b=d.textbbox((0,0),text,font=f); w=b[2]-b[0]+2*padx; h=b[3]-b[1]+2*pady
    im=Image.new("RGBA",(1080,1920),(0,0,0,0)); dd=ImageDraw.Draw(im)
    x=cx-w//2; y=cy-h//2
    dd.rounded_rectangle((x,y,x+w,y+h),radius=h//2.4,fill=bg,outline=border,width=5 if border else 0)
    dd.text((x+padx-b[0],y+pady-b[1]),text,font=f,fill=fg)
    im.save(f"/tmp/rc/{name}.png")
pill("hook","¿SU SUEÑO O SU ABUELA?",66,(20,20,20,255),(255,205,0,255),1260,border=(20,20,20,255))
pill("recap","Matías, 9 años, sueña con ser futbolista",38,(255,255,255,255),(0,0,0,185),1385)
pill("cta","Compártelo · mañana, cap. 5",38,(20,20,20,255),(255,255,255,240),120,cx=630,padx=36,pady=18)
src="/home/claude/matias_video4/Matias_Cap4_B_prueba2.mp4"
out="/home/claude/matias_video4/Matias_Cap4_B_v3.mp4"
TRIM=6.21+0.9
D=50.943-TRIM
fc=(f"[0:v]trim=start={TRIM},setpts=PTS-STARTPTS[v];"
    "[v][1:v]overlay=enable='between(t,0,3.6)'[a];"
    "[a][2:v]overlay=enable='between(t,0.15,3.6)'[b];"
    f"[b][3:v]overlay=enable='gte(t,{D-4.6:.2f})'[c];"
    f"[0:a]atrim=start={TRIM},asetpts=PTS-STARTPTS[aud]")
subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-loop","1","-i","/tmp/rc/hook.png","-loop","1","-i","/tmp/rc/recap.png","-loop","1","-i","/tmp/rc/cta.png",
 "-filter_complex",fc,"-map","[c]","-map","[aud]","-t",f"{D:.2f}","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","44100",out],check=True)
print(D)
