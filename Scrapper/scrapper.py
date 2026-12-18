from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

def scrapeData():

    url = "https://realpython.github.io/fake-jobs"

    try:
        options = Options()


        options.add_argument("--headless=new")

        driver = webdriver.Chrome(options)

        driver.get(url)

        cards = driver.find_elements(By.CSS_SELECTOR, ".card-content")

        Jobs = []
        for card in cards:
            title = card.find_element(By.CSS_SELECTOR, ".title").text
            company_name = card.find_element(By.CSS_SELECTOR, ".company").text
            address = card.find_element(By.CSS_SELECTOR, ".location").text
            time = card.find_element(By.CSS_SELECTOR, "time").text

            Jobs.append(
                {
                    "title" : title,
                    "company_name" : company_name,
                    "address" : address,
                    "posted_at" : time
                }
            ) 

        return Jobs

    except NoSuchElementException as e:
        print(e.msg)