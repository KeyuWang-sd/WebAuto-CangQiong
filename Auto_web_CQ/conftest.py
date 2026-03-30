<<<<<<< HEAD
=======
import allure
>>>>>>> dive2
import yaml
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
<<<<<<< HEAD
import allure  # 新增
=======
>>>>>>> dive2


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
    )

    try:
        driver = webdriver.Chrome(
            options=options,
            desired_capabilities=caps
        )
    except:
        driver = webdriver.Chrome(options=options)

    driver.get(get_base_url())
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


# ============================
<<<<<<< HEAD
# 👇 👇 新增：失败自动截图到 Allure
=======
# 👇 👇 👇 核心：Allure 失败自动截图
>>>>>>> dive2
# ============================
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # 获取用例结果
    outcome = yield
    report = outcome.get_result()

<<<<<<< HEAD
    # 只有用例执行失败才截图
=======
    # 仅当用例执行失败时截图
>>>>>>> dive2
    if report.when == "call" and report.failed:
        try:
            # 获取 driver
            driver = item.funcargs["driver"]
            # 截图并添加到 Allure
            allure.attach(
                driver.get_screenshot_as_png(),
<<<<<<< HEAD
                name="失败截图",
                attachment_type=allure.attachment_type.PNG
            )
        except:
            print("截图失败")
=======
                name="❌ 失败截图",
                attachment_type=allure.attachment_type.PNG
            )
        except Exception as e:
            print(f"截图失败: {e}")
>>>>>>> dive2
