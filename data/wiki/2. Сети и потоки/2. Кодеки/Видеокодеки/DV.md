**DV (Digital Video)** – это стандарт цифрового видео, разработанный в середине 1990-х годов консорциумом ведущих производителей электроники, включая Sony, Panasonic, JVC и Philips. Кодек предназначен для сжатия и записи высококачественного видео на цифровые носители, такие как MiniDV кассеты, DVCAM и Digital8.

### Основные характеристики:

- **Разрешение**: PAL/NTSC, 720x576 (PAL) / 720x480 (NTSC)
- **Частота кадров**: 25 fps (PAL), 29.97 fps (NTSC)
- **Битрейт**: 25 Мбит/с (PAL), 28.8 Мбит/с (NTSC)
- **Цветовая субдискретизация**: 4:2:0 (для NTSC) и 4:1:1 (для PAL)
- **Тип компрессии**: Интра-кадровая компрессия (внутрикадровое сжатие)
- **Алгоритм сжатия**: DCT (Discrete Cosine Transform) + квантование

### Применение:

DV широко использовался в профессиональной и полупрофессиональной видеосъемке до начала массового перехода на HD-форматы. Этот формат был популярен среди операторов, журналистов, создателей документальных фильмов и телевизионных студий благодаря относительно высокому качеству при умеренном битрейте. Формат поддерживался многими камерами и устройствами захвата видео, такими как Panasonic AG-DVX100, Canon XL1 и Sony DSR-PD150.

### Совместимость с ПО:

DV поддерживается большинством профессиональных видеоредакторов, таких как Adobe Premiere Pro, Final Cut Pro, Avid Media Composer и другими. Также он хорошо интегрируется с open-source инструментами, такими как FFmpeg и GStreamer.

### Ограничения и уникальные особенности:

- **Ограничение по разрешению**: DV поддерживает только SD-разрешение (Standard Definition). Это ограничивает его применение в эпоху HD и UHD контента.
- **Внутрикадровый метод сжатия**: Каждый кадр сжимается независимо, что делает DV менее эффективным по сравнению с современными межкадровыми методами сжатия, но упрощает редактирование и монтаж.
- **Четкость изображения**: Благодаря высокой частоте дискретизации цвета (4:1:1 для PAL и 4:2:0 для NTSC) DV обеспечивает высокое качество цветопередачи.

### Алгоритмы кодирования:

DV использует алгоритм сжатия на основе DCT (Discrete Cosine Transform). Вкратце, этот процесс включает следующие шаги:

1. Разбиение кадра на блоки размером 8x8 пикселей.
2. Преобразование каждого блока в частотную область с помощью DCT.
3. Квантование коэффициентов DCT для уменьшения количества данных.
4. Упаковка и запись сжатых данных.

Этот подход схож с JPEG-сжатием изображений. В DV используется **внутрикадровое** сжатие, что позволяет избежать артефактов движения между кадрами.

### Сравнение с другими кодеками:

- [**MPEG-2**](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%A1%D0%BE%D0%B4%D0%B5%D1%80%D0%B6%D0%B0%D0%BD%D0%B8%D0%B5/%D0%A2%D0%B5%D0%BE%D1%80%D0%B8%D1%8F/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/MPEG-2?fileId=56770): MPEG-2 также использует DCT, но добавляет межкадровое сжатие, что улучшает эффективность сжатия за счет предсказания движения. Однако MPEG-2 требует больше ресурсов для декодирования и сложнее в монтаже.
- [**H.264/AVC**](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%A1%D0%BE%D0%B4%D0%B5%D1%80%D0%B6%D0%B0%D0%BD%D0%B8%D0%B5/%D0%A2%D0%B5%D0%BE%D1%80%D0%B8%D1%8F/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/H.264?fileId=56763): H.264 значительно превосходит DV по эффективности сжатия благодаря использованию более сложных методов предсказания движения и компенсации ошибок. Он также поддерживает HD и выше разрешения.
- [**ProRes**](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%A1%D0%BE%D0%B4%D0%B5%D1%80%D0%B6%D0%B0%D0%BD%D0%B8%D0%B5/%D0%A2%D0%B5%D0%BE%D1%80%D0%B8%D1%8F/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/ProRes?fileId=56769): Apple ProRes является альтернативным профессиональным форматом, который предлагает лучшее соотношение качества и размера файла, особенно для пост-продакшн задач.

### Примеры использования в FFmpeg и GStreamer:

#### [FFmpeg](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%A1%D0%BE%D0%B4%D0%B5%D1%80%D0%B6%D0%B0%D0%BD%D0%B8%D0%B5/%D0%A2%D0%B5%D0%BE%D1%80%D0%B8%D1%8F/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/3.%20%D0%9F%D1%80%D0%B8%D0%BB%D0%BE%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F/ffmpeg?fileId=55572):

```bash
ffmpeg -i input.mpg -c:v dvvideo -pix_fmt yuv420p output.dv
```

#### [GStreamer](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%A1%D0%BE%D0%B4%D0%B5%D1%80%D0%B6%D0%B0%D0%BD%D0%B8%D0%B5/%D0%A2%D0%B5%D0%BE%D1%80%D0%B8%D1%8F/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/3.%20%D0%9F%D1%80%D0%B8%D0%BB%D0%BE%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F/gstreamer?fileId=55443):

```python
#!/usr/bin/env python3

import gi
gi.require_version('Gst', '1.0')
from gi.repository import Gst

Gst.init(None)

pipeline = Gst.Pipeline.new("dv_pipeline")
source = Gst.ElementFactory.make("filesrc", None)
decoder = Gst.ElementFactory.make("decodebin", None)
encoder = Gst.ElementFactory.make("dvvideoenc", None)
sink = Gst.ElementFactory.make("filesink", None)

source.set_property("location", "input.mp4")
sink.set_property("location", "output.dv")

pipeline.add(source)
pipeline.add(decoder)
pipeline.add(encoder)
pipeline.add(sink)

source.link(decoder)
decoder.connect("pad-added", lambda src, pad: decoder.link(encoder))
encoder.link(sink)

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
        pass

pipeline.set_state(Gst.State.NULL)
```

DV -- устаревший, но все еще важный стандарт для цифровой видеозаписи для работы с архивным материалом и ретрооборудованием.