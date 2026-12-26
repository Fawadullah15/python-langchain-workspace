from pathlib import Path

file = Path("courses")
file.mkdir(exist_ok=True)

file2 = file / 'python'
file2.mkdir(exist_ok=True)

file3 = file2 / 'java'
file3.mkdir(exist_ok=True)

files_list = [
    'courses/python/python1.py',
    'courses/python/python2.py',
    'courses/python/python3.py',
    'courses/java/java1.java',
    'courses/java/java2.java',
    'courses/python/d.txt'
]


for i in files_list: 
    file = Path(i)
    file.touch(exist_ok=True) 