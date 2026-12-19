from selenium import webdriver
from selenium.webdriver.common.by import By


XPATH_LOCATORS = {
    "sign_up_button": "//button[text()='Sign up']",
    "sign_in_button": "//header//button[text()='Sign In']",
    "guest_log_in_button": "//header//button[text()='Guest log in']",
    "contacts_button": "//header//button[text()='Contacts']",
    "home_button": "//a[@href='/' and contains(@class,'header-link')]",
    "about_button": "//header//button[text()='About']",
    "header": "//header[@class='header bg-basic-dark']",
    "header_logo": "//a[@class='header_logo']",
    "do_more_title": "//h1[text()='Do more!']",
    "text_under_do_more": "//p[contains(text(),'Hillel auto project')]",
    "video_frame": "//iframe[@src='https://www.youtube.com/embed/znjjC0Iw8Wc?showinfo=0&controls=0']",
    "fuel_expenses_img": "//img[@src='/assets/images/homepage/info_1.jpg']",
    "fuel_expenses_title": "//p[text()='Log fuel expenses']",
    "text_under_fuel_expenses_title": "//p[contains(text(),'Keep track of')]",
    "instructions_img": "//img[contains(@src,'info_2.jpg')]",               # "//img[@alt='Instructions']"
    "instructions_and_manuals": "//p[text()='Instructions and manuals']",
    "text_under_instructions_title": "//p[contains(text(),'Watch over 100')]",
    "facebook_link_button": "//a[@class='socials_link' and contains(@href,'facebook')]",
    "telegram_link_button": "//a[@class='socials_link' and contains(@href,'t.me')]",
    "youtube_link_button": "//a[@class='socials_link' and contains(@href,'youtube')]",
    "instagram_link_button": "//a[@class='socials_link' and contains(@href,'instagram')]",
    "linkedin_link_button": "//a[@class='socials_link' and contains(@href,'linkedin')]",
    "ithillel_link": "//a[text()='ithillel.ua']",
    "ithillel_support_link": "//a[text()='support@ithillel.ua']",
    "footer_copyright": "//p[text()='© 2021 Hillel IT school']"
}

CSS_LOCATORS = {
    "sign_up_button": "button.hero-descriptor_btn",
    "sign_in_button": "header button.header_signin",
    "guest_log_in_button": "header button.-guest",
    "contacts_button": "button[appscrollto='contactsSection']",
    "home_button": "nav a[href='/']",
    "about_button": "button[appscrollto='aboutSection']",
    "header": "header.header.bg-basic-dark",
    "header_logo": "a.header_logo",
    "do_more_title": "h1.hero-descriptor_title",
    "text_under_do_more": "p.hero-descriptor_descr",
    "video_frame": "iframe.hero-video_frame",
    "fuel_expenses_img": "img[src='/assets/images/homepage/info_1.jpg']",
    "fuel_expenses_title": ".about-block:has(img[src*='info_1']) .about-block_title",
    "text_under_fuel_expenses_title": ".about-block:has(img[src*='info_1']) .about-block_title + p",
    "instructions_img": "img[src*='info_2.jpg']",
    "instructions_and_manuals": ".about-block:has(img[src*='info_2']) .about-block_title",
    "text_under_instructions_title": ".about-block:has(img[src*='info_2']) .about-block_title + p",
    "facebook_link_button": "a.socials_link[href*='facebook']",
    "telegram_link_button": "a.socials_link[href*='t.me']",
    "youtube_link_button": "a.socials_link[href*='youtube']",
    "instagram_link_button": "a.socials_link[href*='instagram']",
    "linkedin_link_button": "a.socials_link[href*='linkedin']",
    "ithillel_link": "a[href^='https://ithillel']",
    "ithillel_support_link": "a[href^='mailto:']",
    "footer_copyright": "footer p:first-child"
}


driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://guest:welcome2qauto@qauto2.forstudy.space")
for name, locator in XPATH_LOCATORS.items():
    found = driver.find_elements(By.XPATH, locator)
    print(f"XPath {name}: знайдено {len(found)}")

for name, locator in CSS_LOCATORS.items():
    found = driver.find_elements(By.CSS_SELECTOR, locator)
    print(f"CSS   {name}: знайдено {len(found)}")

driver.quit()
