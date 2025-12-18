# Учебный конфигурационный язык – Парсер в YAML

## Описание
Парсер принимает конфигурацию на учебном языке и выводит YAML.  
Поддерживает:
- `def` для констант
- массивы `array(...)`
- выражения `$[...]` с `+`, `max`, `min`
- вложенные массивы и выражения
- комментарии `\` и `/* ... */`

---

## Пример конфигурации

```text
\ Конфигурация веб-сервера
def port = 8080;
def ssl_offset = 443;
def ssl_port = $[+ port ssl_offset];
def max_conn = 1000;
def min_conn = 100;
def timeout = 30;

array(
    port,
    ssl_port,
    max_conn,
    min_conn,
    timeout,
    $[max port ssl_port],
    $[min max_conn min_conn]
)
````

**Вывод:**

```yaml
- 8080
- 8523
- 1000
- 100
- 30
- 8523
- 100
```

---

## Запуск тестов

Для проверки работы парсера запустите каждый тест следующим образом:

```bash
python3 test_parser.py < graphics.conf
```
```bash
python3 test_parser.py < server.conf
```
```bash
python3 test_parser.py < game.conf
```

Каждый тест проверяет:

* обработку констант,
* массивов,
* выражений `$[...]`,
* комментариев,
* вложенных структур.
