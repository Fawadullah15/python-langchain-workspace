from pathlib import Path
file = Path("study")
file.mkdir(exist_ok=True)

file2 = Path("study/python")
file2.mkdir(exist_ok=True)

file3 = Path("study/python/notes.txt")
file3.touch(exist_ok=True)

file4 = Path("study/python/practice.txt")
file4.touch(exist_ok = True)

file5 = Path("study/c++")
file5.mkdir(exist_ok = True)

file6 = Path("study/c++/arrays.txt")
file6.touch(exist_ok = True)

file7 = Path("study/c++/oop.txt")
file7.touch(exist_ok = True)

file8 = Path("study/AI")
file8.mkdir(exist_ok = True)

file9 = Path("study/AI/roadmap.txt")
file9.touch(exist_ok = True)