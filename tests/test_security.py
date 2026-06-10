import os
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE = "https://www.demoblaze.com"

os.makedirs(
    "report/screenshots",
    exist_ok=True
)

SQL_PAYLOADS = [

    ("' OR '1'='1",
     "always true"),

    ("' OR 1=1 --",
     "comment"),

    ("admin'--",
     "bypass"),

    ("' UNION SELECT 1--",
     "union"),

    ("'; DROP TABLE users--",
     "drop table")

]


def test_sql_injection_login(driver):

    driver.get(BASE)

    results = []

    counter = 1

    for payload, desc in SQL_PAYLOADS:

        driver.find_element(
            By.ID,
            "login2"
        ).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.ID, "loginusername")
            )
        )

        username = driver.find_element(
            By.ID,
            "loginusername"
        )

        password = driver.find_element(
            By.ID,
            "loginpassword"
        )

        username.clear()
        password.clear()

        username.send_keys(payload)
        password.send_keys("test")

        driver.find_element(
            By.XPATH,
            "//button[text()='Log in']"
        ).click()

        time.sleep(2)

        vulnerable = (
            len(
                driver.find_elements(
                    By.ID,
                    "logout2"
                )
            ) > 0
        )

        status = (
            "УЯЗВИМ"
            if vulnerable
            else "ЗАЩИЩЕН"
        )

        results.append(
            (
                payload,
                desc,
                status
            )
        )

        driver.save_screenshot(
            f"report/screenshots/sec_01_{counter}.png"
        )

        counter += 1

        try:
            alert = driver.switch_to.alert
            alert.accept()
        except:
            pass

    print("\nSQL Injection Results")

    for r in results:
        print(r)

    assert all(
        r[2] == "ЗАЩИЩЕН"
        for r in results
    )


WEAK_PASSWORDS = [

    ("123", "short"),

    ("password", "dictionary"),

    ("12345678", "numeric"),

    ("aaaaaaaaa", "repeated"),

    ("user@test", "username")

]


def test_weak_password_registration(driver):

    driver.get(BASE)

    results = []

    for pwd, desc in WEAK_PASSWORDS:

        username = (
            f"user_{int(time.time())}"
        )

        driver.find_element(
            By.ID,
            "signin2"
        ).click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.ID, "sign-username")
            )
        )

        driver.find_element(
            By.ID,
            "sign-username"
        ).clear()

        driver.find_element(
            By.ID,
            "sign-username"
        ).send_keys(username)

        driver.find_element(
            By.ID,
            "sign-password"
        ).clear()

        driver.find_element(
            By.ID,
            "sign-password"
        ).send_keys(pwd)

        driver.find_element(
            By.XPATH,
            "//button[text()='Sign up']"
        ).click()

        time.sleep(2)

        status = "НЕИЗВЕСТНО"

        try:

            alert = driver.switch_to.alert

            msg = alert.text

            status = (
                "ЗАЩИЩЕНА"
                if "success" not in msg.lower()
                else "УЯЗВИМА"
            )

            alert.accept()

        except:

            status = "НЕИЗВЕСТНО"

        results.append(
            (
                pwd,
                desc,
                status
            )
        )

    print("\nWeak Password Results")

    for r in results:
        print(r)