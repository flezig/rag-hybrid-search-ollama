**ONVIF (Open Network Video Interface Forum)** – это международный стандарт, разработанный для обеспечения совместимости между различными устройствами видеонаблюдения, такими как IP-камеры, видеорегистраторы ([NVR/DVR](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/3.%20%D0%90%D0%BF%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D1%83%D1%80%D0%B0/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%B0%D0%BF%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D1%83%D1%80%D0%B0/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D1%80%D0%B5%D0%B3%D0%B8%D1%81%D1%82%D1%80%D0%B0%D1%82%D0%BE%D1%80%D1%8B?fileId=58323)), системы контроля доступа и другие устройства безопасности. Основная цель ONVIF заключается в упрощении интеграции различных устройств от разных производителей в единую систему видеонаблюдения, а также в обеспечении возможности их взаимодействия через открытые протоколы.

### Структура стандарта ONVIF

Стандарт ONVIF включает несколько профилей, каждый из которых предназначен для выполнения определенных задач:

#### Профили ONVIF

Вот обновленная таблица с назначением профилей ONVIF в формате списка:

| **Профиль**   | **Назначение**                                                                                                                                              |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------------------|
| Profile S | \- Запись, поиск и воспроизведение видео.<br />- Управление архивами.<br />- Работа с [NVR/DVR](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/3.%20%D0%90%D0%BF%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D1%83%D1%80%D0%B0/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%B0%D0%BF%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D1%83%D1%80%D0%B0/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D1%80%D0%B5%D0%B3%D0%B8%D1%81%D1%82%D1%80%D0%B0%D1%82%D0%BE%D1%80%D1%8B?fileId=58323) системами и камерами с поддержкой записи.                  |
| Profile T | \- Расширенная потоковая передача видео.<br />- Улучшенные алгоритмы сжатия ([H.265](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/2.%20%D0%9A%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%BA%D0%BE%D0%B4%D0%B5%D0%BA%D0%B8/H.265%20%28HEVC%29?fileId=56764)).<br />- Метаданные: детекторы движения, аналитика.                   |
| Profile C | \- Интеграция систем контроля доступа (ACS / СКУД).<br />- Управление дверными замками, считывателями карт и другими элементами физической безопасности. |
| Profile G | \- Управление записью и настройкой камер.<br />- Конфигурация параметров камеры: разрешение, частота кадров, битрейт.                                    |
| Profile Q | \- Быстрое подключение к устройствам.<br />- Минимизация задержек при настройке и управлении устройствами.                                               |
| Profile A | \- Интеграция систем аналитики.<br />- Расширенная обработка данных с видеокамер.                                                                        |
| Profile M | \- Работа с мультимедийным контентом.<br />- Управление аудио- и видеопотоками.                                                                          |

### Техническая реализация стандарта ONVIF

ONVIF использует веб-сервисы для реализации своих функций. Основные компоненты технической реализации включают [HTTP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/HTTP?fileId=56803), [SOAP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/SOAP?fileId=56883) и XML.

#### [HTTP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/HTTP?fileId=56803)

Протокол HTTP (HyperText Transfer Protocol) является основным транспортным уровнем для обмена данными между устройствами ONVIF. Все запросы и ответы передаются через HTTP, что делает взаимодействие простым и доступным для большинства современных платформ и языков программирования.

#### [SOAP](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/SOAP?fileId=56883)

SOAP (Simple Object Access Protocol) – это протокол для обмена структурированными сообщениями в распределённых вычислительных системах. В контексте ONVIF, SOAP используется для передачи запросов и ответов между клиентами и серверами. Сообщения SOAP представляют собой XML-документы, содержащие данные о запросах и ответах.

#### XML

XML (eXtensible Markup Language) – это язык разметки, который используется для описания структуры сообщений SOAP. Каждый запрос и ответ содержат заголовки и тело сообщения, где тело представляет собой XML-документ, содержащий необходимые параметры и данные.

### Onvif в Python

Для работы с ONVIF в Python существует несколько библиотек, которые позволяют легко взаимодействовать с устройствами, поддерживающими этот стандарт. Одной из наиболее популярных библиотек является `onvif_zeep`.

Пример установки библиотеки:

```bash
pip install onvif_zeep
```

### Примеры использования

#### Простое подключение к камере

```python
from onvif import ONVIFCamera

# Подключение к камере
mycam = ONVIFCamera('192.168.0.100', 80, 'admin', 'password')
media_service = mycam.create_media_service()

# Получение списка профилей
profiles = media_service.GetProfiles()
for profile in profiles:
    print(profile.Name)
```

В этом примере мы подключаемся к камере с использованием [IP-адреса](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/IP?fileId=56806), порта, имени пользователя и пароля. Затем получаем список профилей, доступных на этой камере.

#### Управление PTZ (Pan-Tilt-Zoom)

[PTZ-функции](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/3.%20%D0%90%D0%BF%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D1%83%D1%80%D0%B0/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%B0%D0%BF%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D1%83%D1%80%D0%B0/%D0%9A%D0%B0%D0%BC%D0%B5%D1%80%D1%8B/PTZ?fileId=56810) позволяют управлять положением камеры (панорамирование, наклон и масштабирование).

```python
from onvif import ONVIFCamera

# Подключение к камере
mycam = ONVIFCamera('192.168.0.100', 80, 'admin', 'password')
ptz_service = mycam.create_ptz_service()

# Получаем текущие настройки PTZ
request = ptz_service.create_type('GetStatus')
status = ptz_service.GetStatus(StatusToken=request)
print(status.Position)

# Перемещение камеры вверх
request = ptz_service.create_type('ContinuousMove')
request.Velocity.PanTilt.x = 0.1  # Скорость панорамирования
request.Velocity.PanTilt.y = -0.1  # Скорость наклона
ptz_service.ContinuousMove(request)
```

Этот пример демонстрирует, как получить текущее положение камеры и переместить её вверх.

#### Пример команды SOAP для получения статуса PTZ

Вот пример [SOAP-запроса](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/SOAP?fileId=56883) для получения текущего состояния [PTZ](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/3.%20%D0%90%D0%BF%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D1%83%D1%80%D0%B0/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%B0%D0%BF%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D1%83%D1%80%D0%B0/%D0%9A%D0%B0%D0%BC%D0%B5%D1%80%D1%8B/PTZ?fileId=56810):

```xml
<s:Envelope xmlns:s="http://www.w3.org/2003/05/soap-envelope">
  <s:Body>
    <GetStatus xmlns="http://www.onvif.org/ver20/ptz/wsdl">
      <ProfileToken>token</ProfileToken>
    </GetStatus>
  </s:Body>
</s:Envelope>
```

Ответ будет содержать информацию о текущем положении камеры и других параметрах [PTZ](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/3.%20%D0%90%D0%BF%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D1%83%D1%80%D0%B0/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%B0%D0%BF%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D1%83%D1%80%D0%B0/%D0%9A%D0%B0%D0%BC%D0%B5%D1%80%D1%8B/PTZ?fileId=56810).

#### Пример программы управления камерой PTZ с клавиатуры

Для создания программы на Python 3, которая позволит управлять камерой [PTZ](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/3.%20%D0%90%D0%BF%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D1%83%D1%80%D0%B0/%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%B0%D0%BF%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D1%83%D1%80%D0%B0/%D0%9A%D0%B0%D0%BC%D0%B5%D1%80%D1%8B/PTZ?fileId=56810) с помощью клавиш со стрелками и зумом, нужно использовать библиотеку `onvif_zeep` вместе с модулем `keyboard`. Ниже приведен пример кода, который реализует такую функциональность:

```python
import time
from onvif import ONVIFCamera
import keyboard

# Настройки подключения к камере
IP_ADDRESS = '192.168.0.100'
PORT = 80
USERNAME = 'admin'
PASSWORD = 'password'

# Функция для перемещения камеры
def move(ptz, request, timeout):
    ptz.ContinuousMove(request)
    time.sleep(timeout)
    ptz.Stop({'ProfileToken': request.ProfileToken})

# Функция для изменения масштаба (зум)
def zoom(ptz, request, value, timeout):
    request.Velocity.Zoom.value = value
    ptz.ContinuousMove(request)
    time.sleep(timeout)
    ptz.Stop({'ProfileToken': request.ProfileToken})

# Соединяемся с камерой
camera = ONVIFCamera(IP_ADDRESS, PORT, USERNAME, PASSWORD)
ptz = camera.create_ptz_service()

# Получаем текущий профиль
media = camera.create_media_service()
profiles = media.GetProfiles()
token = profiles[0].token

# Запрашиваем статус PTZ
request = ptz.create_type('GetStatus')
status = ptz.GetStatus(StatusToken=token)
position = status.Position

# Создаем начальный запрос для непрерывного движения
continuous_move = ptz.create_type('ContinuousMove')
continuous_move.ProfileToken = token

while True:
    if keyboard.is_pressed("left"):
        continuous_move.Velocity.PanTilt.x = -0.5  # Левый поворот
        move(ptz, continuous_move, 0.25)
    elif keyboard.is_pressed("right"):
        continuous_move.Velocity.PanTilt.x = 0.5  # Правый поворот
        move(ptz, continuous_move, 0.25)
    elif keyboard.is_pressed("up"):
        continuous_move.Velocity.PanTilt.y = -0.5  # Движение вверх
        move(ptz, continuous_move, 0.25)
    elif keyboard.is_pressed("down"):
        continuous_move.Velocity.PanTilt.y = 0.5  # Движение вниз
        move(ptz, continuous_move, 0.25)
    elif keyboard.is_pressed("+") or keyboard.is_pressed("="):
        zoom(ptz, continuous_move, 0.5, 0.25)  # Увеличение (Zoom In)
    elif keyboard.is_pressed("-"):
        zoom(ptz, continuous_move, -0.5, 0.25)  # Уменьшение (Zoom Out)
    
    # Остановка программы по нажатию клавиши ESC
    if keyboard.is_pressed("esc"):
        break

# Завершаем соединение с камерой
camera.close()
```

### Пояснение к коду:

1. **Подключение к камере**: Мы создаем объект `ONVIFCamera` с указанием [IP-адреса](https://drive.miem.tv/index.php/apps/collectives/%D0%A1%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%B2%D0%B8%D0%B4%D0%B5%D0%BE%D1%82%D0%B5%D1%85%D0%BD%D0%BE%D0%BB%D0%BE%D0%B3%D0%B8%D0%B8/%D0%9C%D0%B0%D1%82%D0%B5%D1%80%D0%B8%D0%B0%D0%BB%D1%8B/2.%20%D0%A1%D0%B5%D1%82%D0%B8%20%D0%B8%20%D0%BF%D0%BE%D1%82%D0%BE%D0%BA%D0%B8/5.%20%D0%94%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D1%82%D0%BE%D0%BA%D0%BE%D0%BB%D1%8B/IP?fileId=56806), порта, логина и пароля. Далее создается объект сервиса PTZ (`create_ptz_service`) для управления движением камеры.
2. **Получение профиля**: Для корректной работы с камерой необходимо получить токен профиля. Это делается с помощью метода `GetProfiles`.
3. **Создание запросов**: Мы создаем запросы для движения камеры (`ContinuousMove`), остановки (`Stop`) и изменения масштаба (`zoom`).
4. **Обработка событий клавиатуры**: Модуль `keyboard` отслеживает нажатия клавиш и вызывает соответствующие функции для перемещения камеры или изменения масштаба.
5. **Остановка программы**: Программа завершает свою работу при нажатии клавиши `ESC`.

### Установка зависимостей:

Перед запуском программы убедитесь, что установлены все необходимые зависимости:

```bash
pip install onvif_zeep keyboard
```