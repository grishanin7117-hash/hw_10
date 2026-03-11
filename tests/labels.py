from allure_commons.types import Severity

import allure
from selene import browser, by, have,be



def test_no_labels():
    pass


def test_dynamic_labels_github():
    allure.dynamic.tag("web")
    allure.dynamic.severity(Severity.BLOCKER)
    allure.dynamic.feature("тест гитхаба")
    allure.dynamic.story(
        "проверка названия Issue в репозитории через Web-интерфейс"
    )
    allure.dynamic.link("https://github.com", name="Testing")


@allure.tag("critical")
@allure.severity(Severity.CRITICAL)
@allure.label("owner", "grishanin")
@allure.feature("тест гитхаба")
@allure.story("проверка названия Issue в репозитории через Web-интерфейс")
@allure.link("https://github.com", name="Testing")
def test_decorator_labels():
    pass



@allure.tag("normal")
@allure.severity(Severity.NORMAL)
@allure.label("owner", "grishanin")
@allure.feature("Проверка репозитория")
@allure.story("В репозитории есть вкладка Issues с записью")
@allure.link("https://github.com", name="Testing")

def test_label_issues_github():
    browser.open("https://github.com")

    browser.element(".header-search-button").click()
    browser.element(".FormControl-input").send_keys("eroshenkoam/allure-playwright-example")
    browser.element(".FormControl-input").submit()

    browser.element(by.link_text("eroshenkoam/allure-playwright-example")).click()
    browser.element("#issues-tab").click()

    browser.element("[href='/eroshenkoam/allure-playwright-example/issues/1']").should(be.visible)