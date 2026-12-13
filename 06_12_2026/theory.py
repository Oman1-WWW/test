from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By




urls = ['https://www.ufc.com/athlete/justin-gaethje',
        'https://www.ufc.com/athlete/alex-pereira',
        'https://www.ufc.com/athlete/alexander-volkanovski',
        'https://www.ufc.com/athlete/sean-strickland']


def check(t):
    if t == '':
        return 0
    else:
        return t


driver = webdriver.Chrome()


def safe_get(xpath, default="Нет данных", no_spaces=False):
    try:
        text = driver.find_element(By.XPATH, xpath).text.strip()
        if not text:
            return default
        return ''.join(text.split()) if no_spaces else text.title()
    except NoSuchElementException:
        return default



for url in urls:
    driver.get(url)






fighter_data = {}
fighter_data['Name '] = driver.find_element(By.XPATH,'//*[@id="block-mainpagecontent"]/div/div/div/div[1]/div/div/div[1]/h1').text.title() # Имя
fighter_data['Record '] = driver.find_element(By.XPATH, '//*[@id="block-mainpagecontent"]/div/div/div/div[1]/div/div/div[1]/div[2]/p[2]').text.title() # Рекорд
fighter_data['Legend '] = driver.find_element(By.XPATH, '//*[@id="block-mainpagecontent"]/div/div/div/div[1]/div/div/div[1]/p').text.title() # Прозвище
fighter_data['Weight '] = driver.find_element(By.XPATH, '//*[@id="block-mainpagecontent"]/div/div/div/div[1]/div/div/div[1]/div[1]/p[1]').text.title() # Вес
fighter_data['Strikes Landed '] = check(driver.find_element(By.XPATH, '//*[@id="athlete-stats"]/div/div/div[2]/div[2]/div/div[2]/div[2]/div[2]/dl[1]/dd').text.title()) # Нанёс ударов попавших в цель
fighter_data['Strikes Attempted '] = check(driver.find_element(By.XPATH, '//*[@id="athlete-stats"]/div/div/div[2]/div[2]/div/div[2]/div[2]/div[2]/dl[2]/dd').text.title()) # Всего нанесённых ударов
fighter_data['Takedowns Landed'] = check(driver.find_element(By.XPATH, '//*[@id="athlete-stats"]/div/div/div[2]/div[3]/div/div[2]/div[2]/div[2]/dl[1]/dd').text.title()) # Удачных переводов
fighter_data['Takedowns Attempted'] = check(driver.find_element(By.XPATH, '//*[@id="athlete-stats"]/div/div/div[2]/div[3]/div/div[2]/div[2]/div[2]/dl[2]/dd').text.title()) # Попыток
fighter_data['Power Strike Landed (Per minute)'] = check(driver.find_element(By.XPATH, '//*[@id="athlete-stats"]/div/div/div[2]/div[4]/div/div[1]/div[1]/div[1]').text.title()) # Количество акцентных ударов дошедших до цели
fighter_data['Power Strike Absorbed (Per minute)'] = check(driver.find_element(By.XPATH, '//*[@id="athlete-stats"]/div/div/div[2]/div[4]/div/div[1]/div[2]/div[1]').text.title()) # Количество пропущеных акцентных ударов
fighter_data['Takedown Average (Per 15 minutes)'] = check(driver.find_element(By.XPATH, '//*[@id="athlete-stats"]/div/div/div[2]/div[4]/div/div[2]/div[1]/div[1]').text.title()) # Cреднее количество успешных переводов в партер
fighter_data['Submission Average (Per 15 minutes)'] = check(driver.find_element(By.XPATH, '//*[@id="athlete-stats"]/div/div/div[2]/div[4]/div/div[2]/div[2]/div[1]').text.title()) # Cреднее количество успешных сабмишинов в партер

fighter_data['Significant Strike Defense'] = ''.join(check(driver.find_element(By.XPATH, '//*[@id="athlete-stats"]/div/div/div[2]/div[5]/div/div[2]/div[1]/div[1]').text.split())) # Процент акцентированных (значимых) ударов соперника, которые не дошли до цели
fighter_data['Takedowns Defense'] = ''.join(check(driver.find_element(By.XPATH, '//*[@id="athlete-stats"]/div/div/div[2]/div[5]/div/div[2]/div[2]/div[1]').text.split())) # Защита от борьбы
fighter_data['Average fight time '] = check(driver.find_element(By.XPATH, '//*[@id="athlete-stats"]/div/div/div[2]/div[5]/div/div[3]/div[2]/div[1]').text.title()) # Cреднее время боя
fighter_data['Knockdown Average '] = check(driver.find_element(By.XPATH, '//*[@id="athlete-stats"]/div/div/div[2]/div[5]/div/div[3]/div[1]/div[1]').text.title()) # Нокдауны колво

fighter_slug = url.strip('/').split('/')[-1]
filename = f"{fighter_slug.replace('-', '_')}.json"


with open("example.json", 'w') as f:
    for key, value in fighter_data.items():
        f.write(f"{key.strip()}: {value}\n")

