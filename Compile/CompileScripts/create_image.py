import numpy
from PIL import Image, ImageSequence
import os
import math
from pathlib import Path
import shutil

def process_image(im_file_name, colorable, spaces=2, begining=True):
    global last_frame
    global xPos
    global yPos
    global totalLinesSkipped
    im = Image.open(im_file_name)
    height, width = im.size
    pixel_values = list(im.getdata())
    try:
        pixel_values = numpy.array(pixel_values).reshape((width, height, 3)).tolist()
        defaultLast=[0,0,0]
    except:
        pixel_values = numpy.array(pixel_values).reshape((width, height, 4)).tolist()
        defaultLast=[0,0,0,0]
    text=""
    if begining:
        text="@echo off\nsetlocal enabledelayedexpansion\n"
        if colorable:
            text+="""set r=%~1
set g=%~2
set b=%~3
set x=%~4
set y=%~5
"""
        else:
            text+="""set x=%~1
set y=%~2
"""
        text+="""if defined x (
set x=!x!
) else (
    set x=0
)
if defined y (
    set y=!y!
) else (
    set y=0
)
echo [H[!y!B[!x!G"""
    lineCount=-1
    mvDown=0
    for line in pixel_values:
        mvRight=0
        columCount=-1
        lastPixel=defaultLast
        lineCount+=1
        closeLine=0
        pixelCount=-1
        if not begining:
            lineLastFrame=last_frame[lineCount]
            for pixel in line:
                pixelCount+=1
                for i in range(3):
                    closeLine+=abs(pixel[i] - lineLastFrame[pixelCount][i])
        if (not begining) and closeLine<len(last_frame[lineCount])*5:
            mvDown+=1
            lastPixel=""
        else:
            for pixel in line:
                columCount+=1
                if lastPixel==pixel:
                    text+=" "*spaces
                else:
                    if mvDown>0:
                        text+=f"[{mvDown}B"
                        totalLinesSkipped+=mvDown
                        mvDown=0
                    if mvRight>0:
                        text+=f"[{mvRight*spaces}C"
                        mvRight=0
                    if colorable and (pixel[0:3]!=[0,0,0]):
                        text+=f"[48;2;%r%;%g%;%b%m"+(" "*spaces)
                    else:
                        text+=f"[48;2;{pixel[0]};{pixel[1]};{pixel[2]}m"+(" "*spaces)
                lastPixel=pixel
            text+="\necho [!x!G"
    last_frame=pixel_values
    return(f"{text[:-12]}[0m")

def process_file(im_file_name, colorable=False, video=False):
    global totalLinesSkipped
    global update
    path = "\\output\\Scripts\\".join(os.getcwd().rsplit("\\Compile", 1))
    if colorable:
        path+="colorableImages\\"
    elif video:
        path+='videos\\'
    else:
        path+="images\\"
    out = path+im_file_name.split('\\')[-1].split('.')[0]+".bat"

    if os.path.exists(out):
        if (Path(path).stat().st_mtime < Path(out).stat().st_mtime) and update:
            return

    if (not video):
        open(out,"w").write(process_image(im_file_name, colorable))
    else:
        with Image.open(im_file_name) as gif:
            totalLinesSkipped=0
            batch=""
            first=True
        
            for i, frame in enumerate(ImageSequence.Iterator(gif)):

                clean_frame = frame.convert("RGB")
                clean_frame.save(f"{os.getcwd()}\\temp.png")
                print(f"processing frame: {i}")
                batch+=process_image(f"{os.getcwd()}\\temp.png", colorable, 2, first)
                batch+=f"\necho [H[!y!B[!x!G"
                first=False

            os.remove(f"{os.getcwd()}\\temp.png")
            print(f"{totalLinesSkipped} lines skipped")
            open(out,"w").write(str(batch)+"\n")



global update

#fix updating
update = not ("r" in input("Press enter to update or r to rebuild: ").lower())



if not update:
    #Empty Folder
    path=Path("\\output".join(os.getcwd().rsplit("\\Compile", 1)))
    shutil.rmtree(path, ignore_errors=True)
    path.mkdir(parents=True, exist_ok=True)


#setup constant files

src = Path(".\\CompileScripts\\Constant Files")
dst = Path("\\output".join(os.getcwd().rsplit("\\Compile", 1)))
shutil.copytree(src, dst, dirs_exist_ok=True)

#setup scripts

src = Path(".\\Project\\Scripts")
dst = Path("\\output\\Scripts".join(os.getcwd().rsplit("\\Compile", 1)))
shutil.copytree(src, dst, dirs_exist_ok=True)

folder = Path(".\\Project\\Graphics\\colorableImages")
colorableImages = [str(f.resolve()) for f in folder.iterdir() if f.is_file()]

folder = Path(".\\Project\\Graphics\\images")
images = [str(f.resolve()) for f in folder.iterdir() if f.is_file()]

folder = Path(".\\Project\\Graphics\\videos")
videos = [str(f.resolve()) for f in folder.iterdir() if f.is_file()]

for i in images:
    process_file(i)

for i in colorableImages:
    process_file(i, colorable=True)

for i in videos:
    process_file(i, video=True)