import pyautogui

#현재 활성화 되어있는 모든 윈도우에 대한 정보
# pyautogui.sleep(2)
# aw = pyautogui.getActiveWindow()
# print(aw.title)
# print(aw.size)

# aw = pyautogui.getActiveWindow()
# pyautogui.moveTo(aw.left+50, aw.top+20, duration=1 )

for w in pyautogui.getAllWindows():
    print(w)

titles = pyautogui.getWindowsWithTitle('제목 없음')
print('title')



