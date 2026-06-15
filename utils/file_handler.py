"""
文件处理函数
"""
import hashlib
import os
from utils.logger_handler import logger
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader,TextLoader

# 获取文件的MD5的十六进制字符串
def get_file_md5_hex(filePath):
    if not os.path.exists(filePath):
        logger.error(f"[md5计算]文件{filePath}不存在")
        return
    if not os.path.isfile(filePath):
        logger.error(f"[md5计算]路径{filePath}不是文件")
        return

    md5_obj = hashlib.md5()
    # 4kb分片，避免文件过大爆内存
    chunk_size = 4096
    try:
        with open(filePath,"rb") as f: # rb 二进制读取 必须
            while chunk := f.read(chunk_size):
                md5_obj.update(chunk)
            """
                chunk = f.read(chunk_size)
                while chunk:
                    md5_obj.update(chunk)
                    chunk = f.read(chunk_size)
            """
            md5_hex = md5_obj.hexdigest()
            return md5_hex
    except Exception as e:
        logger.error(f"计算文件{filePath}md5失败,{str(e)}")



# 返回文件夹内的文件列表（允许的文件后缀）
def listdir_with_allowed_type(path: str, allowed_types: tuple[str]):
    files = []
    if not os.path.isdir(path):
        logger.error(f"[listdir_with_allowed_type]{path}不是文件夹")
        return []

    for f in os.listdir(path):
        if f.endswith(allowed_types):
            files.append(os.path.join(path, f))

    return tuple(files)
    # return files


# 加载pdf的文档
def pdf_loader(filepath: str, passwd=None) -> list[Document]:
    return PyPDFLoader(filepath, passwd).load()

# 加载文本文档
def txt_loader(filepath: str) -> list[Document]:
    return TextLoader(filepath, encoding="utf-8").load()












