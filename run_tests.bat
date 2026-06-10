@echo off

pytest tests/test_ui.py -v --html=report/ui_report.html --self-contained-html

pytest tests/test_performance.py -v -s

pytest tests/test_security.py -v -s

pause