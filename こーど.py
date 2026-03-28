#半音階
CHROMATIC = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]

#bを#を変換
ENHARMONIC_FLAT_TO_SHARP = {"Db":"C#","Eb":"D#","Gb":"F#","Ab":"G#","Bb":"A#",}

MAJOR_INTERVALS = [2,2,1,2,2,2,1]

#これはダイアトニックコード用。今使わない。
ROMAN_NUMERALS = ["I","ⅱ","ⅲ","Ⅳ","V","ⅵ","Ⅶ°"]


 #キー名を綺麗にして、#表記に統一して返す

def normalize_key(key:str)-> str:
    key = key.strip().capitalize()
    if len(key) > 1:
       root = key[0].upper()
       accidental = key[1]
       key = root + accidental
    if key in ENHARMONIC_FLAT_TO_SHARP:
       key = ENHARMONIC_FLAT_TO_SHARP[key]
    if key not in CHROMATIC:
        raise ValueError(f"未知のキーです:{key}") 

    return key




def build_MAJOR_SCALE(root:str) -> list[str]:
    if root not in CHROMATIC:
      raise ValueError(f"未知のキーです")
   
    scale = [root]
    idx = CHROMATIC.index(root)

    for step in MAJOR_INTERVALS[:-1]:
     idx = (idx+step) % 12
     scale.append(CHROMATIC[idx])       

    return scale
    
user_key = input("キーを入力: ")
root = normalize_key(user_key)
scale = build_MAJOR_SCALE(root)
print(scale)