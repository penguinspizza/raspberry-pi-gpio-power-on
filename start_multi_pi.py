# start_multi_pi.py

import RPi.GPIO as GPIO
import time
import sys
import argparse

# -------------------- 設定セクション --------------------
#
# ★★★ 将来Piを追加する場合、この辞書に1行追加するだけ ★★★
#
# 'ホスト名': 制御側Piが使用するGPIOピン番号(BCM)
PI_CONFIG = {
    'rp7': 17,
}

# 起動信号を送る時間（秒）
TRIGGER_DURATION = 0.5
# ---------------------------------------------------------


def send_startup_signal(pin_number, hostname):
    """
    指定されたGPIOピンに起動信号を送信する関数
    """
    try:
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(pin_number, GPIO.OUT, initial=GPIO.HIGH)
        
        print(f">>> ホスト名 '{hostname}' (GPIO {pin_number}) に起動信号を送信します...")
        
        # スイッチを押す動作
        GPIO.output(pin_number, GPIO.LOW)
        print(f"    [信号送信中] GPIO {pin_number} をLOWに設定しました。")
        time.sleep(TRIGGER_DURATION)
        
        # スイッチを離す動作
        GPIO.output(pin_number, GPIO.HIGH)
        print(f"    [送信完了] GPIO {pin_number} をHIGHに戻しました。")
        print(">>> 起動シーケンス完了。")

    except Exception as e:
        print(f"エラーが発生しました: {e}", file=sys.stderr)
    finally:
        GPIO.cleanup()
        print(">>> GPIO設定をクリーンアップしました。")


def main():
    """
    コマンドライン引数を処理し、適切なPiに起動信号を送るメイン関数
    """
    # argparseを使ってコマンドライン引数を設定
    parser = argparse.ArgumentParser(
        description="指定したホスト名のRaspberry PiをGPIO経由で起動します。",
        epilog="設定はコード内の PI_CONFIG 辞書で管理されています。"
    )
    parser.add_argument(
        'hostname', 
        choices=PI_CONFIG.keys(), # 選択肢を自動的に設定
        help="起動するRaspberry Piのホスト名を指定します。"
    )
    args = parser.parse_args()

    # 引数から対象のホスト名とGPIOピン番号を取得
    target_hostname = args.hostname
    target_pin = PI_CONFIG[target_hostname]

    # 起動信号を送信
    send_startup_signal(target_pin, target_hostname)


if __name__ == '__main__':
    main()

