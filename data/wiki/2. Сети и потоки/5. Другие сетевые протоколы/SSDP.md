### Протокол SSDP (Simple Service Discovery Protocol)

**SSDP (Simple Service Discovery Protocol)** – это сетевой протокол, который используется для обнаружения служб и устройств в локальной сети. Он основан на модели клиент-сервер и работает поверх [UDP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/UDP?fileId=56805) (User Datagram Protocol). Основная цель протокола – предоставить возможность устройствам находить друг друга без необходимости предварительной настройки или знания [IP-адресов](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/IP?fileId=56806). SSDP является частью набора протоколов [UPnP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/UPnP?fileId=58149) (Universal Plug and Play), разработанного для упрощения взаимодействия между устройствами в домашней сети.

#### Основные компоненты SSDP

Протокол SSDP включает следующие ключевые элементы:

1. **Уведомления**: Устройства могут объявлять о своем присутствии в сети путем отправки специальных сообщений (NOTIFY).
2. **Запросы**: Клиенты могут запрашивать информацию об устройствах и службах в сети, отправляя запросы M-SEARCH.
3. **Ответы**: Устройства отвечают на запросы клиентов, предоставляя информацию о своих возможностях и сервисах.
4. **Описание службы**: Каждое устройство предоставляет XML-документ, содержащий описание поддерживаемых сервисов и их возможностей.

#### Формат сообщений SSDP

Сообщения SSDP отправляются через [UDP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/UDP?fileId=56805) на порт 1900 и используют заголовки HTTP/1.1. Примеры таких сообщений включают:

##### NOTIFY

```
NOTIFY * HTTP/1.1
HOST: 239.255.255.250:1900
CACHE-CONTROL: max-age=1800
LOCATION: http://192.168.1.100:8000/device.xml
NT: upnp:rootdevice
NTS: ssdp:alive
SERVER: Linux/UPnP 1.0 DLNADOC/1.50
USN: uuid:device-12345678::upnp:rootdevice
```

##### M-SEARCH

```
M-SEARCH * HTTP/1.1
HOST: 239.255.255.250:1900
MAN: "ssdp:discover"
MX: 10
ST: upnp:rootdevice
```

##### Ответ на запрос

```
HTTP/1.1 200 OK
CACHE-CONTROL: max-age=1800
DATE: Sat, 01 Jan 2022 00:00:00 GMT
EXT:
LOCATION: http://192.168.1.101:8080/device.xml
SERVER: Linux/UPnP 1.0 DLNADOC/1.50
ST: upnp:rootdevice
USN: uuid:device-12345678::upnp:rootdevice
```

#### Применение SSDP в видеотехнологиях и мультимедиа

В контексте видеотехнологий и мультимедийных систем SSDP играет важную роль при обнаружении и управлении устройствами, такими как медиасервера, телевизоры, ресиверы и другие устройства с поддержкой [UPnP AV](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/UPnP?fileId=58149) (Audio Video). Например, медиаплееры могут использовать SSDP для поиска серверов [DLNA](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/DLNA?fileId=58308) (Digital Living Network Alliance) в сети и получения списка доступных медиа-ресурсов.

#### Реализация SSDP на Python

Для работы с SSDP на Python можно воспользоваться библиотеками, такими как `pyupnp` или `python-upnp`. Рассмотрим пример использования библиотеки `pyupnp`.

```python
import pyupnp.ssdp as ssdp

# Отправка уведомления о наличии устройства
def send_notify():
    location = 'http://192.168.1.100:8000/device.xml'
    nt = 'upnp:rootdevice'
    usn = 'uuid:device-12345678::upnp:rootdevice'
    
    notify_msg = ssdp.create_notify_message(location, nt, usn)
    ssdp.send(notify_msg)

# Обработка запросов от клиентов
def handle_search_request(request):
    if request['ST'] == 'upnp:rootdevice':
        response = ssdp.create_response(request, 'http://192.168.1.100:8000/device.xml', 'upnp:rootdevice')
        return response
    else:
        return None

if __name__ == '__main__':
    # Запускаем слушателя на порту 1900
    listener = ssdp.SSDPListener(handle_search_request)
    listener.start()

    # Отправляем уведомление каждые 30 секунд
    while True:
        send_notify()
        time.sleep(30)
```

Этот код демонстрирует базовую реализацию клиента и сервера SSDP на Python. Сервер отвечает на запросы клиентов, а также периодически отправляет уведомления о своем присутствии в сети.

#### Аналоги SSDP

Из рассматриваемых в данном курсе протоколов, у SSDP есть относительно близкий по своим задачам протокол [WS-Discovery](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/WS%20Discovery?fileId=56922) (Web Services Dynamic Discovery), хотя они и разработаны для разных целей и применяются в различных контекстах.

Несмотря на различия в деталях реализации и областях применения, SSDP и [WS-Discovery](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/WS%20Discovery?fileId=56922) имеют много общего в своей основной функциональности и подходах к решению задачи динамического обнаружения служб в сети..

##### Таблица 1. Сравнение SSDP и WS-Discovery

| **Характеристика**           | **SSDP**                                   | **WS-Discovery**                     |
|--------------------------|----------------------------------------|----------------------------------|
| Цель                     | Динамическое обнаружение служб         | Динамическое обнаружение служб   |
| Модель                   | Клиент-сервер                          | Клиент-сервер                    |
| Транспортный уровень     | UDP                                    | UDP                              |
| Основан на               | HTTP/1.1                               | SOAP                             |
| Механизм уведомлений     | Поддерживается                         | Поддерживается                   |
| Область применения       | Домашние и небольшие офисные сети      | Корпоративные среды              |
| Использование            | UPnP (Universal Plug and Play)         | Веб-сервисы                      |
| Типичные сценарии        | Мультимедийный контент, IoT-устройства | Интеграция бизнес-приложений     |
| Поддерживаемые платформы | Разнообразные устройства и ОС          | Преимущественно корпоративные ОС |
| Спецификация             | Часть UPnP                             | W3C                              |

Помимо SSDP, существуют и другие протоколы, используемые для обнаружения служб и устройств в сетях, которые мы не рассматриваем в этом курсе:

1. **mDNS (Multicast DNS)**: Используется в рамках технологии Zeroconf (Zero Configuration Networking) для автоматического назначения имен хостам и обнаружения служб в локальных сетях.
2. **LLMNR (Link-Local Multicast Name Resolution)**: Применяется в Windows-сетях для разрешения имен в пределах одного сегмента сети.
3. **SLP (Service Location Protocol)**: Протокол, используемый для обнаружения служб в IP-сетях, особенно популярен в Unix-подобных системах.