from selenium.webdriver.chrome.options import Options

import allure
import  pytest
from selenium import webdriver

import yaml



def get_base_url():
    with open("data/login_data.yaml", 'r', encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data["base_url"][0]["localhost"]


@pytest.fixture(scope='function')
def driver():
    url=get_base_url()

    driver=webdriver.Chrome()
    driver.get(url)

    driver.implicitly_wait(10)

    yield driver

    driver.quit()

# @pytest.fixture(scope='function')
# def driver(request):
#     url=get_base_url()
#     driver=webdriver.Chrome()
#     driver.get(url)
#     request.node._driver=driver
#     driver.implicitly_wait(10)
#
#     yield driver
#
#     driver.quit()

# 在 conftest.py 的 fixture 里加上实现失败截图
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        # 截图代码
        driver = item.funcargs["driver"]

        allure.attach(driver.get_screenshot_as_png(), name="error_screenshot", attachment_type=allure.attachment_type.PNG)


