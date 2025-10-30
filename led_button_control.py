# 使用按鍵控制 LED 閃爍速度
# 上鍵加速、下鍵減速
from machine import Pin
import utime

# 設定按鈕腳位，直接初始化為輸入並啟用上拉電阻
btn_up = Pin("Pin.epy.P24", Pin.IN, Pin.PULL_UP)    # 上按鈕
btn_down = Pin("Pin.epy.P8", Pin.IN, Pin.PULL_UP)   # 下按鈕
btn_left = Pin("Pin.epy.P6", Pin.IN, Pin.PULL_UP)   # 左按鈕 (備用)
btn_right = Pin("Pin.epy.P7", Pin.IN, Pin.PULL_UP)  # 右按鈕 (備用)

# 設定內建紅色 LED
led_red = Pin("Pin.epy.R", Pin.OUT)     # 使用內建紅色 LED

def check_button_pressed(btn):
    """檢查按鈕是否被按下 (低電位觸發)"""
    return btn.value() == 0

def main():
    # 初始閃爍間隔時間 (毫秒)
    blink_interval = 1000
    led_state = 0
    last_time = utime.ticks_ms()
    
    # 按鈕防彈跳用的變數
    last_up_press = 0
    last_down_press = 0
    debounce_delay = 200  # 防彈跳延遲時間 (毫秒)
    
    while True:
        current_time = utime.ticks_ms()
        
        # 處理 LED 閃爍
        if utime.ticks_diff(current_time, last_time) >= blink_interval:
            led_state = not led_state
            led_red.value(led_state)
            last_time = current_time
        
        # 檢查上按鈕 - 加速
        if check_button_pressed(btn_up):
            if utime.ticks_diff(current_time, last_up_press) >= debounce_delay:
                blink_interval = max(100, blink_interval // 2)  # 最快限制在 100ms
                last_up_press = current_time
        
        # 檢查下按鈕 - 減速
        if check_button_pressed(btn_down):
            if utime.ticks_diff(current_time, last_down_press) >= debounce_delay:
                blink_interval = min(4000, blink_interval * 2)  # 最慢限制在 4000ms
                last_down_press = current_time
        
        # 短暫延遲避免過度佔用 CPU
        utime.sleep_ms(10)

# 啟動主程式
if __name__ == '__main__':
    main()