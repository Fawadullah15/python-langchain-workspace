import shutil
# from pathlib import Path
# file = Path('trash')
# file.mkdir()
d = ['shutil/f.exe']
for i in d :

    shutil.move(
        i,
        'trash/'
    )



