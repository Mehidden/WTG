# WTG
### Trying my hand at graphics on the windows terminal

Windows Terminal Graphics takes advantage of conhosts ability(that seems to have been lost in the new windows terminal) to set the font size in the shortcut, once it's set to a small number you can set background colors for each pixel and draw the images with 2 spaces representing a pixel.

[![Video Title](https://img.youtube.com/vi/Z2WPbo5TMSM/hqdefault.jpg)](https://www.youtube.com/watch?v=Z2WPbo5TMSM)

## Running:

By default it's a simple gradient test, video test, and image test

All files to run are in /output/

To start it run "run.bat"

"run.bat" along with the shortcut sets up the terminal in the correct way while "Script.bat" actually handles the display of images

## Compiling:

All files to compile are in /Compile/

run "python_setup.bat" to download libraries

run "python_run.bat" to compile everything(or update)

### Images:

The folder /Project/ hosts all the images in /Graphics/ and catagorises the different type of images you can use

I have only tested gifs as "videos"

### Scripting:

The folder /Scripts/ should host all the .bat files you need to run whatever

Script.bat is the file ran on startup

To render images in this you should use "call images/{name}.bat {xPos} {yPos}"

To render colorable images you should use "call colorableImages/{name}.bat {r} {b} {g} {xPos} {yPos}"

Videos works exactly like images but videos/ "call videos/{name}.bat {xPos} {yPos}"


## update 1:

* Finally released the tools, after heavy rewrite for ease of use
* Major rewrite of README.md
* I lost my original copy of my test and quit png so they're different and worse. I couldn't find the font either :/