import easyocr
import numpy as nm
from loguru import logger

class OCRReader:
    def __init__(self, lang=['ch_sim', 'en'], gpu=True):
        logger.info(f"正在初始化 OCR (语言: {lang}, GPU: {gpu})...")
        try:
            self.reader = easyocr.Reader(lang, gpu=gpu)
        except Exception as e:
            logger.error(f"OCR 初始化失败: {e}")
            raise e

    def read_text(self, img):
        """识别图片中的文字"""
        # 如果是 PIL Image，转换为 numpy 数组
        if hasattr(img, 'convert'):
             img = nm.array(img)
        
        result = self.reader.readtext(img)
        return result

    def read_text_as_string(self, img):
        """识别图片中的文字并合并为字符串"""
        result = self.read_text(img)
        text = "".join([item[1] for item in result]).replace(" ", "")
        return text
