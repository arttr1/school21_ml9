# ML9. Convolutional Neural Networks

Проект — введение в свёрточные нейронные сети (CNN) и задачи классификации изображений: от LeNet-5 с нуля до transfer learning на предобученных backbone-моделях с аугментациями.

## Датасет

[Zindi Gesture Data](https://zindi.africa/) — изображения жестов рук, классификация на 9 классов (`Temple`, `Church`, `Enough/Satisfied`, `Me`, `Love`, `Mosque`, `Seat`, `You`, `Friend`).

## Задания

1. **Подготовка данных**
   - Загрузить датасет жестов, изучить данные, удалить дубликаты и некорректно размеченные примеры
   - Разбить на train/validation (33% на валидацию)

2. **Custom Dataset и DataLoader**
   - Написать кастомный PyTorch `Dataset` для чтения изображений (OpenCV) и меток (pandas)
   - Создать `DataLoader` для train и validation

3. **LeNet-5**
   - Собрать архитектуру LeNet-5 на предопределённых слоях PyTorch (Conv2d, Pooling, Linear, опционально Dropout)

4. **Train/validation цикл**
   - Реализовать базовый цикл обучения с проверкой качества на валидации
   - Loss — Cross Entropy, метрика — ROC AUC, цель: ROC AUC > 0.75

5. **Transfer learning**
   - Взять предобученный backbone (рекомендуется resnet18), заменить голову
   - Дообучить 2-4 эпохи, цель: ROC AUC > 0.9

6. **Аугментации**
   - Применить аугментации из библиотеки `albumentations`, проверить влияние на качество

7. **MixUp и CutMix**
   - Реализовать и протестировать в пайплайне обучения, сравнить с базовым вариантом

### Bonus

- Test-Time-Augmentation (TTA): усреднение предсказаний для оригинального и отражённого изображения, оценить прирост ROC AUC

## Что было сделано

### src/ml9_lib.py

- `clear_duplicates(images_path)` — поиск дубликатов изображений по MD5-хэшу содержимого файла, удаление дубликатов с диска и возврат списка удалённых ID для фильтрации меток

### src/ml9.ipynb

- **EDA & Data Preparation**: анализ распределения классов, удаление дубликатов через `ml9_lib.clear_duplicates`, разбиение train/val
- **Custom Dataset & DataLoader**: класс `GestureDataset` — чтение изображений через OpenCV, ресайз, аугментации `albumentations`, нормализация, кодирование меток
- **LeNet-5**: класс `MyModel` — 2 свёрточных слоя с MaxPool, полносвязные слои с Dropout
- **Train/Val Loop**: обучение LeNet-5 с нуля (SGD с momentum), трекинг loss и ROC AUC (one-vs-rest) по эпохам
- **Pretrained Backbone**: transfer learning на resnet18 (через `timm`) с Adam
- **Albumentations**: аугментации (HorizontalFlip, RandomBrightnessContrast) поверх ResNet18
- **MixUp & CutMix**: функции `mixup_batch`/`cutmix_batch` — смешение изображений и меток по Beta-распределению, сравнение baseline/MixUp/CutMix
- **Bonus — TTA**: сравнение ROC AUC с усреднением предсказаний оригинала и горизонтально отражённого изображения и без него

Итоговая задача — мультиклассовая классификация (9 классов жестов), метрика — ROC AUC (one-vs-rest).
