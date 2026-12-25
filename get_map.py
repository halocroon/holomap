# Скачивает файлы карты из репозитория автора: github.com/MrChocolateAddict/Subnautica3DMap
from urllib.request import urlretrieve

BASE = "https://raw.githubusercontent.com/MrChocolateAddict/Subnautica3DMap/main/"
for name in ["heightmap_16bit.png", "Layer1.glb", "Layer2.glb", "Layer3.glb"]:
    print("Скачиваю", name)
    urlretrieve(BASE + name, name)
print("Готово")
