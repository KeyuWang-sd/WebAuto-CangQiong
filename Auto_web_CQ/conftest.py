import allure
import yaml
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options


def get_base_url():
    with open("data/login_data.yaml", 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f)
    return data["base_url"][0]["localhost"]


@pytest.fixture(scope='function')
def driver():
    # --------------------------
    # 绝杀代码：强制清空所有配置
    # --------------------------
    options = Options()

    # 强制删除所有可能的 pageLoadStrategy
    caps = options.to_capabilities()
    if 'pageLoadStrategy' in caps:
        del caps['pageLoadStrategy']
    if 'pageloadstrategy' in caps:
        del caps['pageloadstrategy']

    # 完全干净启动
    service = Service(
        executable_path="chromedriver.exe",
        # 禁止自动管理（防止它乱加配置）
        # 如果你本地有 chromedriver 就用这个，最干净
    )

    try:
        driver = webdriver.Chrome(
            options=options,
            desired_capabilities=caps  # 用干净的配置
        )
    except:
        # 备用：最干净的启动方式
        driver = webdriver.Chrome(options=options)

    driver.get(get_base_url())
    driver.implicitly_wait(10)
    yield driver
    driver.quit()
    try:
        if hasattr(driver, 'get_screenshot_as_png'):
            # 获取用例结果
            status = pytest.current_test_case_call.excinfo
            if status is not None:
                # 截图
                png = driver.get_screenshot_as_png()
                allure.attach(png, name="失败截图", attachment_type=allure.attachment_type.PNG)
    except:
        pass

    driver.quit()

    @pytest.hookimpl(tryfirst=True, hookwrapper=True)
    def pytest_runtest_makereport(item, call):
        outcome = yield
        rep = outcome.get_result()
        if rep.when == "call":
            item.excinfo = rep.longrepr
            pytest.current_test_case_call = rep




