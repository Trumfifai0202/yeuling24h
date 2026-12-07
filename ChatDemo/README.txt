CHAT DEMO PROJECT - Windows 10 + Redmi 13C

FILES
- chat.html: chat interface demo, auto messages + send box
- apple_lyrics.py: terminal animation for VS Code
- start_server.bat: serves the chat page to your phone
- run_effect.bat: starts the terminal animation

SETUP
1. Install Python 3 from https://www.python.org/downloads/
   During setup, tick "Add Python to PATH".
2. Extract this folder, for example to C:\ChatDemo.
3. Open CMD in this folder and run: py --version
4. Double-click start_server.bat.
5. On Windows, allow Python through Private network firewall if asked.
6. Find PC IPv4:
   - Open another CMD and run: ipconfig
   - Find "IPv4 Address" under the Wi-Fi adapter, e.g. 192.168.1.15
7. Connect Redmi and PC to the same Wi-Fi.
8. On Redmi Chrome, open: http://PC-IP:8000/chat.html
   Replace PC-IP with the IPv4 address from step 6.
9. Open this folder in VS Code. Open apple_lyrics.py and run:
   py apple_lyrics.py
   Or double-click run_effect.bat.

OPTIONAL: MIRROR PHONE ON PC
- Download scrcpy for Windows from https://github.com/Genymobile/scrcpy/releases
- Extract it to C:\scrcpy.
- Enable Developer options > USB debugging on the phone.
- Connect USB, accept the debugging prompt.
- In CMD run: C:\scrcpy\scrcpy.exe --always-on-top --window-title="Redmi 13C"
- Place the mirrored phone window over VS Code to match the reference video.

NOTES
- This is a fictional chat UI demo, not Instagram and not connected to any messaging account.
- Keep the PC and phone on the same Wi-Fi.
- If the page does not load, check the PC IPv4 address, firewall permission,
  and that the server window is still open.
- Stop the server with Ctrl+C. Stop the Python effect with Ctrl+C.
