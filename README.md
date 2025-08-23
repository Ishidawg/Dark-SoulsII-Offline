# Dark Souls 2 Offline 💀
> Software thats make Dark Souls 2 Offline.

A **Simple** and **easy** GUI which *block and allow programs connections*. *You can use this with every program tho*, I just called it related to **Dark Souls 2** because it's the **only game** that **does not have** a internet connection *toggle*  inside of the game.

This works **only for Windows** because the main functionality is to *check*, *set* and *delete* rules on Windows Defaults Firewall. As python is mostly a *"front-end" for C*, I use it's default libraries: `subprocess`, `sys` and `ctypes` to mess with firewall rules and system files, also [`customtkinter`](https://customtkinter.tomschimansky.com/) and [`nuitka`](https://nuitka.net/) to make the GUI and the executable file.

## GUI look
*It just works...*
<div align="center">
    <div align="center">
        <img alt="GUI" src="https://github.com/Ishidawg/Dark-SoulsII-Offline/blob/main/images/Capture1.PNG?raw=true">
    </div>
    <div align="center">
        <img alt="GUI" src="https://github.com/Ishidawg/Dark-SoulsII-Offline/blob/main/images/Capture2.PNG?raw=true">
    </div>
    <div align="center">
        <img alt="GUI" src="https://github.com/Ishidawg/Dark-SoulsII-Offline/blob/main/images/Capture3.PNG?raw=true">
    </div>
</div>

## Installation and Use
Just access the [release page](https://github.com/Ishidawg/Dark-SoulsII-Offline/releases/tag/1.0) and download any version *(`.zip` or `.7z`)*. *I really don't recall what I was thinking back in the day to compress into two format files with no diff between the content of them...*

**IMPORTANT!**
To use, please **execute as administrator**. It need to be this way because to *create* and *delete* rules on firewall it requires elevated privileges.

## *Other*
*If Microsoft Windows Defender detects as a virus, it is a false positive, because its was python file thats is now compiled to .exe. I already submitted to microsoft that is a false positive, so maybe it is not a problem anymore*.
