VLC Media Player — это не только плеер мультимедийных файлов, он также позволяет работать с видео- и аудиопотоками через командную строку. 

#### Основные возможности VLC при работе с командной строкой:

1. **Запуск видеофайлов и их трансляция**  
   VLC позволяет запускать медиафайлы и транслировать их ([RTP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/4.%20%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B%20%D0%BC%D0%B5%D0%B4%D0%B8%D0%B0%D1%81%D1%82%D1%80%D0%B8%D0%BC%D0%B8%D0%BD%D0%B3%D0%B0/RTP?fileId=56988), [RTSP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/4.%20%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B%20%D0%BC%D0%B5%D0%B4%D0%B8%D0%B0%D1%81%D1%82%D1%80%D0%B8%D0%BC%D0%B8%D0%BD%D0%B3%D0%B0/RTSP?fileId=55631), [HTTP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/HTTP?fileId=56803) и [UDP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/UDP?fileId=56805).
2. **Захват экрана**  
   С помощью VLC можно захватить содержимое рабочего стола и передать его в виде потока.
3. **Транскодирование потоков**  
   Возможность изменять параметры видеопотока, такие как разрешение, битрейт, кодек и формат контейнера.
4. **Запись потоков**  
   Запись входящего видеопотока в файл для последующего использования.

---

#### Примеры команд для работы с видеопотоками

##### Захват экрана и передача по RTP:

```bash
vlc screen:// :screen-fps=30 :screen-caching=100 --sout '#transcode{vcodec=h264,vb=800,fps=25,width=1280,height=720}:rtp{dst=239.255.12.42,port=1234,sdp=rtsp://192.168.1.10:8080/test.sdp}'
```

Этот пример показывает, как захватить экран компьютера и отправить его по протоколу [RTP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/4.%20%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B%20%D0%BC%D0%B5%D0%B4%D0%B8%D0%B0%D1%81%D1%82%D1%80%D0%B8%D0%BC%D0%B8%D0%BD%D0%B3%D0%B0/RTP?fileId=56988) на указанный [IP-адрес](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/IP?fileId=56806) и порт. Параметры `vcodec`, `vb` и `fps` определяют кодек, битрейт и частоту кадров соответственно.

##### Стриминг файла по RTSP:

```bash
vlc /path/to/video.mp4 --sout '#transcode{vcodec=h264,vb=2000,fps=24,width=640,height=480}:rtp{sdp=rtsp://localhost:554/stream.sdp}'
```

Эта команда транслирует локальный видеофайл по протоколу [RTSP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/4.%20%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B%20%D0%BC%D0%B5%D0%B4%D0%B8%D0%B0%D1%81%D1%82%D1%80%D0%B8%D0%BC%D0%B8%D0%BD%D0%B3%D0%B0/RTSP?fileId=55631). Здесь задаются параметры кодека, битрейта, разрешения и частоты кадров.

##### Транскодирование и запись видеопотока:

```bash
vlc rtsp://example.com/live.stream --sout '#transcode{vcodec=mp4v,vb=1024,fps=15,aenc=none}:std{access=file,mux=ts,dst=/path/to/output.ts}'
```

В этом примере происходит прием потока [RTSP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/4.%20%D0%9F%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B%20%D0%BC%D0%B5%D0%B4%D0%B8%D0%B0%D1%81%D1%82%D1%80%D0%B8%D0%BC%D0%B8%D0%BD%D0%B3%D0%B0/RTSP?fileId=55631), его транскодирование с использованием кодека  [MPEG-4](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/MPEG-4?fileId=56771) Visual и сохранение в файл формата TS.

##### Захват веб-камеры и стриминг по HTTP:

```bash
vlc v4l2:///dev/video0 --sout '#transcode{vcodec=theo,vb=512,fps=20,width=320,height=240}:http{mux=ogg,dst=:8080/stream.ogv}'
```

Здесь производится захват видео с веб-камеры (`/dev/video0`) и его трансляция по протоколу  [HTTP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/HTTP?fileId=56803) с использованием кодека [Theora](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/Theora?fileId=58112).

---

#### Заключение

VLC является мощным инструментом для работы с видеопотоками, позволяя инженерам по компьютерным сетям легко создавать, обрабатывать и передавать потоки по различным протоколам. Использование командной строки открывает широкие возможности для автоматизации процессов трансляции и записи медиа, делая VLC незаменимым средством для решения множества задач в области сетевых технологий.