import keyboard

def hello():
    print("안녕하세요!")
def up():
    print("위")
def down():
    print("아래")
def left():
    print("왼")
def right():
    print("오")
keyboard.add_hotkey('space', hello)
keyboard.add_hotkey('w', up)
keyboard.add_hotkey('s', down)
keyboard.add_hotkey('a', left)
keyboard.add_hotkey('d', right)

print("스페이스바를 누르면 인사합니다. 종료하려면 ESC")
keyboard.wait('esc')