# HoloMap for Subnautica

Голографическая 3D-карта Subnautica в браузере: позиция игрока в реальном времени, скан пещер, метки и слои.

## Запуск

1. Установи в игру [BepInEx pack](https://github.com/toebeann/BepInEx.Subnautica).
2. Собери мод (путь к игре поменяй в `HoloMod/HoloMod.csproj`): `dotnet build HoloMod -c Release`
3. Скопируй `HoloMod/bin/Release/net472/HoloMod.dll` в `Subnautica/BepInEx/plugins`.
4. Скачай карту: `python get_map.py`
5. Запусти `python server.py` и открой http://localhost:8000/holo.html

## Источники

Модели пещер и карта высот: [MrChocolateAddict/Subnautica3DMap](https://github.com/MrChocolateAddict/Subnautica3DMap). Эти файлы не входят в репозиторий и скачиваются у автора.
