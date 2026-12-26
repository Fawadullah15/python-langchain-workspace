# Method	Purpose
# .touch()	Create file
# .exists()	Check existence
# .is_file()	Check file
# .is_dir()	Check folder
# .mkdir()	Create folder
# .write_text()	Write text
# .read_text()	Read text
# .unlink()	Delete file
# .rmdir()

from pathlib import Path
file = Path("Fawadullah Folder")
file.mkdir(exist_ok = True)

file2 = Path("Fawadullah Folder/notes.txt")
file2.touch(exist_ok = True)

file2.write_text('My name is fawadullah khan')

print(file2.read_text())



