# Практическая работа

Автоматизация, Производительность и Базовая Безопасность

## Установка

pip install -r requirements.txt

## UI тестирование

pytest tests/test_ui.py -v --html=report/ui_report.html --self-contained-html

## Производительность

pytest tests/test_performance.py -v -s

## Нагрузочное тестирование

locust -f locustfile.py

или

locust -f locustfile.py --headless -u 50 -r 5 -t 2m --html=report/locust_report.html

## Безопасность

pytest tests/test_security.py -v -s