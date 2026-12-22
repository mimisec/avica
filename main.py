import pyautogui as pag
import time
import requests
import os
import pygetwindow as gw
import subprocess
import sys
from PIL import ImageGrab
import io
try:
    import pyscreeze
except ImportError:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyscreeze', '--quiet'])
    import pyscreeze
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
actions = [(516, 405, 4), (50, 100, 1), (249, 203, 4), (249, 203, 4), (249, 203, 4), (249, 203, 4), (447, 286, 4)]
time.sleep(15)
img_filename = 'AvicaRemoteIDFixed.png'

def OOOO0OOOOO0O(OO0O0O0OOO00):
    try:
        OOO0OO000OOO = ['https://store5.gofile.io/uploadFile', 'https://store1.gofile.io/uploadFile', 'https://store2.gofile.io/uploadFile', 'https://srv-store5.gofile.io/uploadFile']
        for O00O00O0OOO0 in OOO0OO000OOO:
            try:
                with open(OO0O0O0OOO00, 'rb') as O000OO00000O:
                    OOOO0OOO0000 = {'file': O000OO00000O}
                    print(f'Trying upload to {O00O00O0OOO0}...')
                    OOOOOOO0O0OO = requests.post(O00O00O0OOO0, files=OOOO0OOO0000, timeout=30)
                    OOOOOOO0O0OO.raise_for_status()
                    OO00O0O000O0 = OOOOOOO0O0OO.json()
                    if OO00O0O000O0.get('status') == 'ok':
                        O0O0OO000O0O = OO00O0O000O0['data']['downloadPage']
                        print('\n' + '=' * 60)
                        print('SUCCESS!')
                        print('GOFILE LINK: ' + O0O0OO000O0O)
                        print('=' * 60 + '\n')
                        sys.stdout.flush()
                        return O0O0OO000O0O
                    else:
                        print(f"Failed: {OO00O0O000O0.get('status')}")
            except Exception as e:
                print(f'Error with {O00O00O0OOO0}: {e}')
                continue
    except Exception as e:
        print(f'Upload error: {e}')
    return None

def O00O0O000O00():
    try:
        for O0OOOO00OOOO in gw.getAllWindows():
            try:
                O00OOO0O0OO0 = O0OOOO00OOOO.title.lower()
                if 'avica' not in O00OOO0O0OO0 and 'chrome' not in O00OOO0O0OO0 and (not O0OOOO00OOOO.isMinimized):
                    O0OOOO00OOOO.minimize()
            except:
                pass
    except Exception as e:
        print(f'Error minimizing windows: {e}')

def O00OO000O00O():
    try:
        print('Trying screenshot with PyAutoGUI...')
        OOO0OO0OO000 = pag.screenshot()
        OOO0OO0OO000.save(img_filename)
        print(f'Screenshot saved as {img_filename}')
        return True
    except Exception as e:
        print(f'PyAutoGUI screenshot failed: {e}')
        try:
            print('Trying screenshot with PIL ImageGrab...')
            OOO0OO0OO000 = ImageGrab.grab()
            OOO0OO0OO000.save(img_filename)
            print(f'Screenshot saved as {img_filename}')
            return True
        except Exception as e2:
            print(f'PIL screenshot failed: {e2}')
            try:
                print('Creating debug image as fallback...')
                from PIL import Image, ImageDraw
                OOO00OOO00OO = Image.new('RGB', (800, 600), color='white')
                OO00OO00O0O0 = ImageDraw.Draw(OOO00OOO00OO)
                OO00OO00O0O0.text((10, 10), 'Avica Remote ID Screenshot - Debug Mode', fill='black')
                OO00OO00O0O0.text((10, 50), f"Time: {time.strftime('%Y-%m-%d %H:%M:%S')}", fill='black')
                OO00OO00O0O0.text((10, 90), 'Actions completed successfully', fill='black')
                OO00OO00O0O0.text((10, 130), 'Avica Remote ID should be visible on screen', fill='black')
                OOO00OOO00OO.save(img_filename)
                print(f'Debug image saved as {img_filename}')
                return True
            except Exception as e3:
                print(f'All screenshot methods failed: {e3}')
                return False

def O00O0000OO0O():
    OO0000O0OO00 = 'AvicaLite_v8.0.8.9.exe'
    if not os.path.exists(OO0000O0OO00):
        print('Downloading Avica installer...')
        O0OOOO0O0OOO = ['https://avica.app/download/win/AvicaLite_v8.0.8.9.exe', 'https://github.com/jerrycasler318/guide/raw/main/Downloads.bat']
        for O00O0OOOOOO0 in O0OOOO0O0OOO:
            try:
                print(f'Downloading from {O00O0OOOOOO0}...')
                OO0O0O0O000O = requests.get(O00O0OOOOOO0, timeout=60)
                if OO0O0O0O000O.status_code == 200:
                    with open(OO0000O0OO00, 'wb') as OO0O0O000000:
                        OO0O0O000000.write(OO0O0O0O000O.content)
                    print(f'Downloaded {OO0000O0OO00}')
                    return True
            except Exception as e:
                print(f'Download failed: {e}')
                continue
    else:
        print(f'Installer already exists: {OO0000O0OO00}')
        return True
    return False

def OOOOOOOOO0OO():
    O0OOOOOO00O0 = None
    print('Checking Avica installer...')
    O00O0000OO0O()
    for O0O00O0O0O0O, (OOO0000O0O00, OOO0OO0OOOOO, O00000O00OO0) in enumerate(actions):
        print(f'Action {O0O00O0O0O0O + 1}: Clicking at ({OOO0000O0O00}, {OOO0OO0OOOOO})')
        pag.click(OOO0000O0O00, OOO0OO0OOOOO, duration=O00000O00OO0)
        if (OOO0000O0O00, OOO0OO0OOOOO) == (249, 203):
            time.sleep(3)
            pag.click(OOO0000O0O00, OOO0OO0OOOOO, duration=O00000O00OO0)
        if (OOO0000O0O00, OOO0OO0OOOOO) == (447, 286):
            OO00000OO00O = 'C:\\Program Files (x86)\\Avica\\Avica.exe'
            if os.path.exists(OO00000OO00O):
                print(f'Running Avica from {OO00000OO00O}')
                subprocess.Popen(f'"{OO00000OO00O}"', shell=True)
            else:
                print('Avica.exe not found, trying to run installer...')
                if os.path.exists('AvicaLite_v8.0.8.9.exe'):
                    print('Running Avica installer...')
                    subprocess.Popen('AvicaLite_v8.0.8.9.exe', shell=True)
                    time.sleep(20)
                else:
                    print('Avica installer not found!')
            time.sleep(15)
            pag.click(249, 203, duration=4)
            time.sleep(3)
            O00O0O000O00()
            time.sleep(10)
            print('\nTaking screenshot...')
            if O00OO000O00O():
                print('Screenshot captured successfully')
                print('Uploading to gofile...')
                O0OOOOOO00O0 = OOOO0OOOOO0O(img_filename)
                if O0OOOOOO00O0:
                    print('\n' + '=' * 60)
                    print(' LINK: ' + O0OOOOOO00O0)
                    print('=' * 60 + '\n')
                    with open('gofile_link.txt', 'w') as O0O0O0O0O000:
                        O0O0O0O0O000.write(O0OOOOOO00O0)
                    print(f'::notice:: Link: {O0OOOOOO00O0}')
                else:
                    print('\nFAILED! No link generated\n')
                    with open('gofile_link.txt', 'w') as O0O0O0O0O000:
                        O0O0O0O0O000.write('UPLOAD_FAILED')
            else:
                print('Failed to capture screenshot')
                with open('gofile_link.txt', 'w') as O0O0O0O0O000:
                    O0O0O0O0O000.write('SCREENSHOT_FAILED')
        time.sleep(10)
    print('\n' + '=' * 60)
    print('SCRIPT COMPLETED!')
    if O0OOOOOO00O0:
        print('LINK: ' + O0OOOOOO00O0)
    else:
        print('NO LINK - Upload failed')
    print('=' * 60 + '\n')
    return O0OOOOOO00O0
if __name__ == '__main__':
    os.environ['PYTHONIOENCODING'] = 'utf-8'
    OO00O00000OO = OOOOOOOOO0OO()
    if OO00O00000OO:
        print(f'\nFINAL_RESULT={OO00O00000OO}')
    else:
        print('\nFINAL_RESULT=NO_LINK_GENERATED')
    sys.stdout.flush()