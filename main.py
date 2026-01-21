import sys
import os
import easyocr
from loguru import logger

# Ensure root is in path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from games.xianyu.main import xianyu

def main():
    print("Game Helper")
    print("1. 咸鱼之王")
    
    choice = input("Select game (default 1): ")
    
    if choice == '1' or choice == '':
        logger.info("Initializing Xianyu King...")
        
        try:
            # Initialize OCR
            logger.info("Loading OCR (GPU=True)...")
            reader = easyocr.Reader(['ch_sim', 'en'], gpu=True)
            game = xianyu(reader)
            
            print("\nSelect task:")
            print("1. Auto Pass (推图)")
            print("2. Auto Tower (推塔)")
            print("3. Auto Answer (答题)")
            print("4. Auto Fish (钓鱼)")
            
            task = input("Select task: ")
            
            if task == '1':
                game.task_auto_pass()
            elif task == '2':
                game.task_auto_tower()
            elif task == '3':
                game.task_auto_answer()
            elif task == '4':
                game.task_auto_fish()
            else:
                print("Invalid task")
        except Exception as e:
            logger.error(f"Error: {e}")

if __name__ == "__main__":
    main()

