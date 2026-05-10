from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from portal_class import Portal

service = Service(executable_path="chromedriver.exe")
driver = webdriver.Chrome(service=service)


def get_articles_by_css_selector(portal: Portal, search: str):

    articles = find_relevant_articles_grid(portal, search)
    links = articles.find_elements(By.CSS_SELECTOR, portal.link_select)

    for link in links:
        relevant_article_href = link.get_attribute("href")
        if relevant_article_href != None:
            print(relevant_article_href)
    print("\n")


def get_articles_by_class_name(portal: Portal, search: str):
    articles = find_relevant_articles_grid(portal, search)
    links = articles.find_elements(By.CLASS_NAME, portal.link_select)

    for link in links:
        relevant_article_href = link.find_element(By.TAG_NAME, "a").get_attribute(
            "href"
        )
        if relevant_article_href != None:
            print(relevant_article_href)
    print("\n")


def find_relevant_articles_grid(portal: Portal, search: str):
    driver.get(portal.portal_link)
    click_on_element_by_xpath(portal.cookies_accept_xpath)
    click_on_element_by_xpath(portal.open_search_field_button_xpath)
    send_search_string_to_input_field(portal.input_field_xpath, search)
    click_on_element_by_xpath(portal.click_search_button_xpath)

    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.XPATH, portal.article_grid_xpath))
    )
    print(f"Articles from {portal.portal_link}")
    return driver.find_element(By.XPATH, portal.article_grid_xpath)


def click_on_element_by_xpath(element_xpath: str):
    if element_xpath != None:
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.XPATH, element_xpath))
        )
        accept_button = driver.find_element(By.XPATH, element_xpath)
        accept_button.click()


def send_search_string_to_input_field(input_field_xpath: str, search: str):
    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.XPATH, input_field_xpath))
    )
    search_element = driver.find_element(By.XPATH, input_field_xpath)
    search_element.send_keys(search)
