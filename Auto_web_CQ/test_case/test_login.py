import yaml
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException

def ddt(yamlpath):
    f=open(yamlpath,'r',encoding="utf-8")
    data=yaml.safe_load( f)
    return pytest.mark.parametrize("data", data["test_data"])


@ddt("data/login_data.yaml")

def test_wky(driver,data):

    # 2. 定位账号输入框并输入 admin
    # 使用显式等待确保输入框可点击（应对页面加载延迟）
    username_input = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='账号' or @name='username' or @id='username']"))
    )
    username_input.clear()  # 清空输入框（防止有默认值）
    username_input.send_keys(data['username'])

    # 3. 定位密码输入框并输入 123456
    password_input = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='密码' or @name='password' or @id='password']"))
    )
    password_input.clear()
    password_input.send_keys(data['password'])

    login_button = WebDriverWait(driver, 10).until(

        EC.element_to_be_clickable((By.CSS_SELECTOR, "#app > div > div > div > form > div:nth-child(4) > div > button"))
    )
    login_button.click()


    # 4. 核心断言：精准获取 el-message 弹窗文本
    try:
        actual_msg = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                (By.XPATH, "(//div[contains(@class, 'el-message--error')])[last()]//p[@class='el-message__content']")
            )
        ).text
    except TimeoutException:
        # 登录成功，没有错误提示 → actual_msg 设为 None
        actual_msg = None

    # 在断言前加入
    print(f"YAML预期msg: {data['msg']}, 类型: {type(data['msg'])}")
    print(f"接口实际msg: {actual_msg}, 类型: {type(actual_msg)}")

    # 5. 用 YAML 中的 msg 进行对比
    assert data["msg"] == actual_msg, f"断言失败！预期:{data['msg']}，实际:{actual_msg}"
    print(f"✅ 断言成功：{actual_msg}")








