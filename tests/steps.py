from time import sleep

import allure
from selene import browser, by, have,be

def test_dynamic_github():
    with allure.step("Открываем главную страницу"):
        browser.open("https://github.com")

    with allure.step("Ищем репозиторий"):
        browser.element(".header-search-button").click()
        browser.element(".FormControl-input").send_keys("eroshenkoam/allure-playwright-example")
        browser.element(".FormControl-input").submit()

    with allure.step("Переходим по ссылке репозитория"):
        browser.element(by.link_text("eroshenkoam/allure-playwright-example")).click()

    with allure.step("Кликаем по табу Issues"):
        browser.element("#issues-tab").click()

    with allure.step("Проверяем, что есть Issues с названием  Не работает переход по табу Issues"):
        browser.element("[href='/eroshenkoam/allure-playwright-example/issues/1']").should(be.visible)



def test_decorator_steps():
    open_main_page()
    search_for_repositiry("eroshenkoam/allure-playwright-example")
    go_to_repository("eroshenkoam/allure-playwright-example")
    open_tab()
    should_see_requests_with_text("Не работает переход по табу Issues")


@allure.step("Открываем главную страницу")
def open_main_page():
    browser.open("https://github.com")


@allure.step("Ищем репозиторий {repo}")
def search_for_repositiry(repo):
    browser.element(".header-search-button").click()
    browser.element(".FormControl-input").send_keys(repo)
    browser.element(".FormControl-input").submit()


@allure.step("Переходим по ссылке репозитория {repo}")
def go_to_repository(repo):
    browser.element(by.link_text(repo)).click()


@allure.step("Кликаем по табу requests")
def open_tab():
    browser.element("#issues-tab").click()


@allure.step("Проверяем, что есть Pull request с текстом {text}")
def should_see_requests_with_text(text):
    browser.element("[href='/eroshenkoam/allure-playwright-example/issues/1']").should(have.exact_text(f'{text}'
        ))