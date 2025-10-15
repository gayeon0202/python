import pyautogui

#pyautogui.sleep(2)
#p = pyautogui.position()
#print(p)

#pyautogui.sleep(2)
#pyautogui.moveTo(1758, 95, duration=2)
#pyautogui.click(1758, 95, duration=2)

# pyautogui.mouseInfo()

# pyautogui.sleep(2)
# print(pyautogui.position())

# pyautogui.moveTo(41, 39, duration=0.5)
# pyautogui.move(100, 100, duration=0.5)
# pyautogui.move(100, 100, duration=0.5)

# pyautogui.sleep(2)
# print(pyautogui.posirion())

# pyautogui.sleep(2)
# pyautogui.moveTo(1186, 234, duration=0.5)
# pyautogui.drag(100, 100, duration=0.5)

pyautogui.sleep(2)
manage = pyautogui.locateOnScreen('data/manage.png')
print(manage)
pyautogui.click(manage)

# p=pyautogui.position()
# pyautogui.click(p.x, p.y)

# pyautogui.move(p.x, p.y, duration=0.5)
# pyautogui.drag(100, 100, duration=0.5)
