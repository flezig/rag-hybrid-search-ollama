**TCP (Transmission Control Protocol)** – это транспортный уровень протокола модели OSI, который обеспечивает надёжную передачу данных между двумя хостами через сеть [IP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/IP?fileId=56806). Основные характеристики:

## Особенности TCP

1. **Надежность**: TCP гарантирует доставку пакетов за счет использования подтверждения приема (ACK), повторной передачи потерянных сегментов и контроля перегрузки сети.
2. **Контроль потока**: TCP использует механизм скользящего окна для управления потоком данных, чтобы отправитель не переполнял буфер получателя.
3. **Управление соединением**: Перед началом передачи данных устанавливается соединение (три этапа рукопожатия: SYN, SYN+ACK, ACK).
4. **Последовательная передача**: Данные передаются последовательно, и TCP следит за тем, чтобы пакеты были собраны в правильном порядке у получателя.
5. **Проверка целостности**: Использует контрольные суммы для проверки целостности каждого сегмента.
6. **Поддерживает мультиплексирование**: Позволяет нескольким приложениям использовать одно сетевое подключение одновременно благодаря портам.
7. **Протокол работает медленнее**, чем [UDP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/UDP?fileId=56805), из-за необходимости подтверждений и установления соединения.

---

## Сравнение с [UDP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/UDP?fileId=56805) (User Datagram Protocol):

1. **Ненадежность**: UDP не гарантирует доставку пакетов, так как отсутствует подтверждение получения данных и повторная передача потерянных пакетов.
2. **Отсутствие контроля потока**: Нет механизма управления потоком данных, поэтому отправитель может передавать данные быстрее, чем их способен обработать получатель.
3. **Нет установления соединения**: Передача данных начинается сразу без предварительного согласования параметров связи.
4. **Быстрота**: UDP работает значительно быстрее, поскольку отсутствуют механизмы обеспечения надежности.
5. **Применение**: Используется в случаях, когда скорость важнее надежности, например, в потоковом видео, голосовых звонках, онлайн-играх.

---

## Сравнение с [ICMP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/ICMP?fileId=58164) (Internet Control Message Protocol):

1. **Функция**: ICMP используется для диагностики состояния сети и обмена сообщениями об ошибках. Например, сообщения о недоступности хоста или невозможности маршрутизации.
2. **Не предназначен для передачи пользовательских данных**: В отличие от TCP и UDP, ICMP не передает пользовательские данные, а служит исключительно для служебных целей.
3. **Примеры сообщений**: Echo Request/Reply (используется утилитой `ping`), Destination Unreachable, Time Exceeded.

---

## Использование TCP в стриминге

### [FFmpeg](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/3.%20%D0%9F%D1%80%D0%B8%D0%BB%D0%BE%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F/ffmpeg?fileId=55572)

В FFmpeg для этого используется параметр `rtsp_transport` с значением `tcp`. Вот пример команды для воспроизведения [RTSP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/4.%20%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B%20%D0%BC%D0%B5%D0%B4%D0%B8%D0%B0%D1%81%D1%82%D1%80%D0%B8%D0%BC%D0%B8%D0%BD%D0%B3%D0%B0/RTSP?fileId=55631)-потока по TCP:

```bash
ffmpeg -rtsp_transport tcp -i rtsp://example.com/live.sdp output.mp4
```

Здесь:

- `-rtsp_transport tcp`: указывает FFmpeg использовать TCP для передачи RTSP-потока.
- `rtsp://example.com/live.sdp`: URL источника RTSP-потока.
- `output.mp4`: выходной файл, куда будет записан декодированный поток.

### [GStreamer](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/3.%20%D0%9F%D1%80%D0%B8%D0%BB%D0%BE%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F/gstreamer?fileId=55443)

В GStreamer для этого также применяется параметр `rtsp-config`, чтобы задать использование TCP. Пример команды для воспроизведения [RTSP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/4.%20%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B%20%D0%BC%D0%B5%D0%B4%D0%B8%D0%B0%D1%81%D1%82%D1%80%D0%B8%D0%BC%D0%B8%D0%BD%D0%B3%D0%B0/RTSP?fileId=55631)-потока по TCP:

```bash
gst-launch-1.0 rtspsrc location=rtsp://example.com/live.sdp ! decodebin ! autovideosink
```

Добавляем параметр `rtsp-config=interval=0,latency=0,tcp`:

```bash
gst-launch-1.0 rtspsrc location=rtsp://example.com/live.sdp rtsp-config=interval=0,latency=0,tcp ! decodebin ! autovideosink
```

Здесь:

- `rtsp-config=interval=0,latency=0,tcp`: указывает GStreamer использовать TCP для передачи [RTSP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/4.%20%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B%20%D0%BC%D0%B5%D0%B4%D0%B8%D0%B0%D1%81%D1%82%D1%80%D0%B8%D0%BC%D0%B8%D0%BD%D0%B3%D0%B0/RTSP?fileId=55631)-потока.
- `decodebin`: элемент для автоматического выбора подходящего декодера.
- `autovideosink`: выводит видеопоток на экран.