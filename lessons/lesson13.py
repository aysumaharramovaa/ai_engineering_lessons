import requests
from pathlib import Path

CURRENT_DIR= Path(__file__).parent
IMAGES_DIR = CURRENT_DIR / 'img'
IMAGES_DIR.mkdir(exist_ok=True, parents=True)
# print('faylin yeri' , CURRENT_DIR)

BASE_URL = 'https://api.dicebear.com/11.x/pixel-art/'

def path_yarat(adamin_adi, sheklin_formati):
    #adamin_adi = 'ali'
    #sheklin_formati = 'png'
    file_path = IMAGES_DIR / f'{adamin_adi}.{sheklin_formati}'
    return file_path

def sekli_yukle(adamin_adi: str, sheklin_formati, **kwargs):
#sheklin_formati = 'png'
#adamin_adi = 'ali'
    url = f'{BASE_URL}{sheklin_formati}'
    #kwargs = {
    #   "size":256,
    #  "rotate":0,
    # "eyesVariant":"variant09"
    #}
    
    params={
    "seed": "Ali" 
    }

    for k,v in kwargs.items():
        params[k] = v
        params

    response = requests.get(
        url,    
        params=params
        #{
        #    "send": adamin_adi.capitalize(),
         #   "size":256,
          #  "rotate":0,
           # "eyesVariant":"variant09"
           # }
    )
    return response

response = sekli_yukle('Ali' , 'png')
file_path = path_yarat('Ali' , 'png')

def shekli_save_et(response, file_path):
    with file_path.open(mode='wb') as f:
        f.write(response.content)


shekli_save_et(response, file_path)

#print(response)
#print(path_yarat('ali' , 'png'))



