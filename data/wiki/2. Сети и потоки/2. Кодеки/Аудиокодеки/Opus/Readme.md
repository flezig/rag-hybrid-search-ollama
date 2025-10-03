**Кодек Opus**

Opus – это открытый аудиокодек, разработанный для передачи высококачественного звука через интернет и другие сетевые среды. Он был создан консорциумом IETF (Internet Engineering Task Force) и стандартизирован в RFC 6716. Основные особенности:

### Области применения

- **VoIP**: Опус широко используется в приложениях VoIP благодаря своей низкой задержке и высокой устойчивости к потерям пакетов.
- **Стриминг аудио**: Применяется в стриминговых сервисах, таких как YouTube, Twitch и Spotify, обеспечивая высокое качество звука при минимальных битрейтах.
- **Игры**: Используется в онлайн-играх для голосового чата между игроками.
- **Видеоконференции**: Включение в системы видеосвязи, такие как Zoom, Google Meet и Microsoft Teams.

### Лицензия

Опус лицензируется под BSD-like лицензией, которая позволяет использовать кодек без ограничений в коммерческих и некоммерческих проектах. Кодек является свободным от патентных отчислений.

### Эффективность

Опус поддерживает широкий диапазон битрейтов: от 6 до 510 кбит/с. При этом он обеспечивает высокую устойчивость к потере данных за счет встроенных механизмов восстановления сигнала. Кодек использует технологию CELP (Code Excited Linear Prediction), что позволяет достичь высокого качества звука даже при низких битрейтах.

#### Сравнение с другими кодеками

- [**MP3**](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%A1%D0%BE%D0%B4%D0%B5%D1%80%D0%B6%D0%B0%D0%BD%D0%B8%D0%B5/%D0%A2%D0%B5%D0%BE%D1%80%D0%B8%D1%8F/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%90%D1%83%D0%B4%D0%B8%D0%BE/MP3?fileId=56864): Opus превосходит MP3 по качеству звука при одинаковых битрейтах, особенно на низких битрейтах (ниже 64 кбит/с).
- [**AAC**](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%A1%D0%BE%D0%B4%D0%B5%D1%80%D0%B6%D0%B0%D0%BD%D0%B8%D0%B5/%D0%A2%D0%B5%D0%BE%D1%80%D0%B8%D1%8F/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%90%D1%83%D0%B4%D0%B8%D0%BE/AAC?fileId=56865): Opus также лучше AAC на низких битрейтах, но на высоких битрейтах разница менее заметна.
- [**Vorbis**](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%A1%D0%BE%D0%B4%D0%B5%D1%80%D0%B6%D0%B0%D0%BD%D0%B8%D0%B5/%D0%A2%D0%B5%D0%BE%D1%80%D0%B8%D1%8F/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%90%D1%83%D0%B4%D0%B8%D0%BE/Vorbis?fileId=57120): Opus имеет меньшую задержку и лучшую устойчивость к потерям пакетов по сравнению с Vorbis.

Чаще всего этот кодек сравнивают с более распространенными MP3 и AAC. Выделим основные пользовательские отличия: 

1. **Задержка**: Opus имеет значительно меньшую задержку. Это достигается за счет использования коротких окон преобразования и адаптивного выбора длины кадра.
2. **Качество на низких битрейтах**: На низких битрейтах (менее 48 кбит/с) Opus превосходит MP3 и AAC по качеству звучания. Это связано с использованием более эффективных методов квантования и кодирования.
3. **Устойчивость к потерям**: Opus обладает встроенными механизмами восстановления потерянных данных, что делает его более устойчивым к ошибкам передачи.
4. **Поддержка переменного битрейта**: Opus поддерживает переменный битрейт (VBR), что позволяет адаптироваться к изменяющимся условиям канала связи и сохранять высокое качество звука.

### Совместимость с ПО

Опус поддерживается большинством современных медиа-плееров и браузеров, включая Firefox, Chrome, Edge, [VLC](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%A1%D0%BE%D0%B4%D0%B5%D1%80%D0%B6%D0%B0%D0%BD%D0%B8%D0%B5/%D0%A2%D0%B5%D0%BE%D1%80%D0%B8%D1%8F/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/3.%20%D0%9F%D1%80%D0%B8%D0%BB%D0%BE%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F/VLC?fileId=57103) и MPlayer. Также он интегрирован в популярные фреймворки для работы с мультимедиа, такие как FFmpeg и GStreamer.

### Примеры использования

#### Кодирование через FFmpeg

```bash
ffmpeg -i input.wav -c:a libopus -b:a 96k output.opus
```

Этот пример показывает, как закодировать WAV-файл в формат Opus с битрейтом 96 кбит/с.

#### Кодирование через GStreamer

```python
import gi
gi.require_version('Gst', '1.0')
from gi.repository import Gst

Gst.init(None)

pipeline = Gst.Pipeline.new("audio-conversion")
src = Gst.ElementFactory.make("filesrc", None)
src.set_property("location", "input.wav")
decode = Gst.ElementFactory.make("wavparse", None)
encode = Gst.ElementFactory.make("opusenc", None)
sink = Gst.ElementFactory.make("filesink", None)
sink.set_property("location", "output.opus")

pipeline.add(src)
pipeline.add(decode)
pipeline.add(encode)
pipeline.add(sink)

src.link(decode)
decode.link(encode)
encode.link(sink)

pipeline.set_state(Gst.State.PLAYING)
bus = pipeline.get_bus()
msg = bus.timed_pop_filtered(Gst.CLOCK_TIME_NONE, Gst.MessageType.ERROR | Gst.MessageType.EOS)

if msg:
    t = msg.type
    if t == Gst.MessageType.ERROR:
        err, debug = msg.parse_error()
        print("Error: %s" % err, debug)
    elif t == Gst.MessageType.EOS:
        print("End of stream reached.")
    else:
        pass

pipeline.set_state(Gst.State.NULL)
```

Этот пример демонстрирует использование библиотеки GStreamer для декодирования WAV-файла и последующего кодирования его в формат Opus.