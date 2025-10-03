**MP4 (MPEG-4 Part 14)** – это формат мультимедийного контейнера, который используется для хранения видео, аудио, субтитров и других данных. Он основан на стандарте ISO/IEC 14496-12 (MPEG-4 Part 12), который определяет структуру контейнеров, используемых для цифрового мультимедиа. Формат MP4 широко применяется благодаря своей совместимости с различными устройствами и платформами, а также поддержке потоковой передачи через интернет.

## Основные характеристики MP4

### Структура файла MP4

Файл MP4 состоит из блоков, называемых **атомами** (*atoms*). Каждый атом имеет уникальный идентификатор (четырехбайтный код) и содержит определенный набор данных. Вот несколько ключевых атомов:

- `ftyp`: Указывает тип файла и его совместимость с другими версиями стандарта.
- `moov`: Содержит метаданные о файле, включая информацию о треках, их параметрах и времени воспроизведения.
- `mdat`: Хранит медиаданные (видео, аудио).
- `trak`: Описывает трек (например, видео или аудиодорожку).
- `mvhd`: Заголовок фильма, содержащий общую информацию о файле.

::: warn
При записи MP4 метаданные файла пишутся в конце. При аварийном обрыве записи до сохранения метаданных вся записанная информация становится нечитаемой! 

:::

::: success
Для записи используйте [MKV](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%BE%D0%BD%D1%82%D0%B5%D0%B9%D0%BD%D0%B5%D1%80%D1%8B/MKV?fileId=57724), потом переносите без пережатия потоки в контейнер MP4 для большей совместимости с различным ПО. Так делает [OBS](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/3.%20%D0%9F%D1%80%D0%B8%D0%BB%D0%BE%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F/OBS?fileId=56886), если установить формат записи [MKV](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%BE%D0%BD%D1%82%D0%B5%D0%B9%D0%BD%D0%B5%D1%80%D1%8B/MKV?fileId=57724).

:::

### Поддерживаемые кодеки

В MP4 могут использоваться различные кодеки для сжатия видео и аудио. Некоторые из наиболее распространенных:

- **Видео**: [H.264 (AVC)](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/H.264?fileId=56763), [H.265 (HEVC)](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/H.265%20%28HEVC%29?fileId=56764), [VP9](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/VP9?fileId=56768), [AV1](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/AV1?fileId=56793).
- **Аудио**: AAC, MP3, AC-3, Opus.

### Спецификация

Формат MP4 регламентируется стандартом ISO/IEC 14496-14, который описывает следующие аспекты:

- **Треки**: Файлы MP4 могут содержать несколько треков, каждый из которых может включать видео, аудио, текстовые данные (субтитры) или другие типы информации.
- **Потоки**: Внутри каждого трека могут находиться потоки, представляющие собой последовательности кадров (для видео) или пакетов (для аудио).
- **Синхронизация**: Для синхронизации потоков используются временные метки (timestamps), чтобы обеспечить правильное воспроизведение мультимедиаконтента.

### Использование [FFmpeg](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/3.%20%D0%9F%D1%80%D0%B8%D0%BB%D0%BE%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F/ffmpeg?fileId=55572)

#### Конвертация файла в MP4

```bash
ffmpeg -i input.mov -c:v libx264 -crf 23 -pix_fmt yuv420p -c:a aac output.mp4
```

Здесь:

- `input.mov` — исходный файл.
- `libx264` — кодек для сжатия видео (H.264).
- `crf 23` — параметр качества (чем меньше значение, тем выше качество).
- `yuv420p` — цветовой формат.
- `aac` — кодек для сжатия аудио.
- `output.mp4` — выходной файл.

#### Извлечение аудиодорожки из MP4

```bash
ffmpeg -i video.mp4 -vn -acodec copy audio.aac
```

Здесь:

- `video.mp4` — входной файл.
- `-vn` — отключение видео.
- `-acodec copy` — копирование аудиопотока без перекодирования.
- `audio.aac` — выходной аудиофайл.

### Использование [GStreamer](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/3.%20%D0%9F%D1%80%D0%B8%D0%BB%D0%BE%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F/gstreamer?fileId=55443)

GStreamer предоставляет гибкий фреймворк для создания графов обработки мультимедийных данных. Вот пример простого проигрывателя MP4-файла:

```python
import gi
gi.require_version('Gst', '1.0')
from gi.repository import Gst

Gst.init(None)

pipeline = Gst.Pipeline.new("player")
source = Gst.ElementFactory.make("filesrc", None)
source.set_property("location", "video.mp4")
decoder = Gst.ElementFactory.make("decodebin", None)
sink = Gst.ElementFactory.make("autovideosink", None)

pipeline.add(source)
pipeline.add(decoder)
pipeline.add(sink)

source.link(decoder)
decoder.connect("pad-added", lambda d, p: decoder.link(sink))

pipeline.set_state(Gst.State.PLAYING)

bus = pipeline.get_bus()
msg = bus.timed_pop_filtered(Gst.CLOCK_TIME_NONE, Gst.MessageType.ERROR | Gst.MessageType.EOS)

if msg:
    t = msg.type
    if t == Gst.MessageType.ERROR:
        err, debug = msg.parse_error()
        print(f"Error: {err.message}")
    elif t == Gst.MessageType.EOS:
        print("End of stream reached.")
    else:
        print(f"Unexpected message received: {t}")

pipeline.set_state(Gst.State.NULL)
```

Этот скрипт воспроизводит файл `video.mp4`, используя элементы `filesrc`, `decodebin` и `autovideosink`.

## 