from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

urls = [
    'https://www.ufc.com/athlete/justin-gaethje',
    'https://www.ufc.com/athlete/alex-pereira',
    'https://www.ufc.com/athlete/alexander-volkanovski',
    'https://www.ufc.com/athlete/sean-strickland'
]

driver = webdriver.Chrome()
driver.implicitly_wait(5)


def safe_get(xpath, default=0, no_spaces=False):
    try:
        text = driver.find_element(By.XPATH, xpath).text.strip()
        if not text:
            return default
        return ''.join(text.split()) if no_spaces else text.title()
    except NoSuchElementException:
        return default


def get_fight_result(fight_index, fighter_slug):
    last_name = fighter_slug.split('-')[-1].lower()
    card_xpath = f'//*[@id="athlete-record"]/div[2]/div/div/section/ul/li[{fight_index}]'

    try:
        # Берём ВЕСЬ текст карточки боя и разбиваем по строкам
        lines = [line.strip().lower() for line in driver.find_element(By.XPATH, card_xpath).text.splitlines() if
                 line.strip()]

        # Ищем строку с "vs" (например, "topuria vs gaethje")
        title = next((line for line in lines if " vs " in line), "")
        if not title or "win" not in lines:
            return "Lose"

        left_fighter, right_fighter = title.split(" vs ", 1)

        html = driver.find_element(By.XPATH, card_xpath).get_attribute("innerHTML").lower()

        # Разрезаем HTML карточки по слову >win<
        if ">win<" in html:
            before_win, after_win = html.split(">win<", 1)
            # Если фамилия левого бойца встречается в картинке/тексте ДО >win<, а правого ПОСЛЕ — значит Win стоит по центру (у правого)
            if last_name in left_fighter and left_fighter.strip() not in before_win:
                return "Win"
            if last_name in right_fighter and left_fighter.strip() in before_win:
                return "Win"

        return "Lose"
    except NoSuchElementException:
        return "Lose"


for url in urls:
    driver.get(url)

    fighter_slug = url.strip('/').split('/')[-1]

    fighter_data = {}
    fighter_data['Name'] = safe_get('//*[@id="block-mainpagecontent"]/div/div/div/div[1]/div/div/div[1]/h1')
    fighter_data['Record'] = safe_get('//*[@id="block-mainpagecontent"]/div/div/div/div[1]/div/div/div[1]/div[2]/p[2]',
                                      default="0-0-0")
    fighter_data['Legend'] = safe_get('//*[@id="block-mainpagecontent"]/div/div/div/div[1]/div/div/div[1]/p',
                                      default="None Legend")
    fighter_data['Weight'] = safe_get('//*[@id="block-mainpagecontent"]/div/div/div/div[1]/div/div/div[1]/div[1]/p[1]')

    fighter_data['Strikes Landed'] = safe_get(
        '//*[@id="athlete-stats"]/div/div/div[2]/div[2]/div/div[2]/div[2]/div[2]/dl[1]/dd')
    fighter_data['Strikes Attempted'] = safe_get(
        '//*[@id="athlete-stats"]/div/div/div[2]/div[2]/div/div[2]/div[2]/div[2]/dl[2]/dd')
    fighter_data['Takedowns Landed'] = safe_get(
        '//*[@id="athlete-stats"]/div/div/div[2]/div[3]/div/div[2]/div[2]/div[2]/dl[1]/dd')
    fighter_data['Takedowns Attempted'] = safe_get(
        '//*[@id="athlete-stats"]/div/div/div[2]/div[3]/div/div[2]/div[2]/div[2]/dl[2]/dd')
    fighter_data['Power Strike Landed (Per minute)'] = safe_get(
        '//*[@id="athlete-stats"]/div/div/div[2]/div[4]/div/div[1]/div[1]/div[1]')
    fighter_data['Power Strike Absorbed (Per minute)'] = safe_get(
        '//*[@id="athlete-stats"]/div/div/div[2]/div[4]/div/div[1]/div[2]/div[1]')
    fighter_data['Takedown Average (Per 15 minutes)'] = safe_get(
        '//*[@id="athlete-stats"]/div/div/div[2]/div[4]/div/div[2]/div[1]/div[1]')
    fighter_data['Submission Average (Per 15 minutes)'] = safe_get(
        '//*[@id="athlete-stats"]/div/div/div[2]/div[4]/div/div[2]/div[2]/div[1]')

    fighter_data['Significant Strike Defense'] = safe_get(
        '//*[@id="athlete-stats"]/div/div/div[2]/div[5]/div/div[2]/div[1]/div[1]', default="0%", no_spaces=True)
    fighter_data['Takedowns Defense'] = safe_get(
        '//*[@id="athlete-stats"]/div/div/div[2]/div[5]/div/div[2]/div[2]/div[1]', default="0%", no_spaces=True)
    fighter_data['Average fight time'] = safe_get(
        '//*[@id="athlete-stats"]/div/div/div[2]/div[5]/div/div[3]/div[2]/div[1]', default="0:00")
    fighter_data['Knockdown Average'] = safe_get(
        '//*[@id="athlete-stats"]/div/div/div[2]/div[5]/div/div[3]/div[1]/div[1]')
    fighter_data['KO/TKO'] = safe_get('//*[@id="athlete-stats"]/div/div/div[2]/div[8]/div/div/div/div[1]/div[2]')
    fighter_data['Submission'] = safe_get('//*[@id="athlete-stats"]/div/div/div[2]/div[8]/div/div/div/div[3]/div[2]')
    fighter_data['Decision'] = safe_get('//*[@id="athlete-stats"]/div/div/div[2]/div[8]/div/div/div/div[2]/div[2]')

    fighter_data['Last Fight'] = safe_get('//*[@id="athlete-record"]/div[2]/div/div/section/ul/li[1]/article/div[2]/h3')
    fighter_data['Last Fight Date'] = safe_get(
        '//*[@id="athlete-record"]/div[2]/div/div/section/ul/li[1]/article/div[2]/div[1]')
    fighter_data['Last Fight Result'] = get_fight_result(1, fighter_slug)
    fighter_data['Last Fight Method'] = safe_get(
        '//*[@id="athlete-record"]/div[2]/div/div/section/ul/li[1]/article/div[2]/div[2]/div[3]/div[2]')
    fighter_data['Last Fight Rounds'] = safe_get(
        '//*[@id="athlete-record"]/div[2]/div/div/section/ul/li[1]/article/div[2]/div[2]/div[1]/div[2]')
    fighter_data['Last Fight Time'] = safe_get(
        '//*[@id="athlete-record"]/div[2]/div/div/section/ul/li[1]/article/div[2]/div[2]/div[2]/div[2]')

    fighter_data['Second Fight'] = safe_get(
        '//*[@id="athlete-record"]/div[2]/div/div/section/ul/li[2]/article/div[2]/h3')
    fighter_data['Second Fight Date'] = safe_get(
        '//*[@id="athlete-record"]/div[2]/div/div/section/ul/li[2]/article/div[2]/div[1]')
    fighter_data['Second Fight Result'] = get_fight_result(2, fighter_slug)
    fighter_data['Second Fight Method'] = safe_get(
        '//*[@id="athlete-record"]/div[2]/div/div/section/ul/li[2]/article/div[2]/div[2]/div[3]/div[2]')
    fighter_data['Second Fight Rounds'] = safe_get(
        '//*[@id="athlete-record"]/div[2]/div/div/section/ul/li[2]/article/div[2]/div[2]/div[1]/div[2]')
    fighter_data['Second Fight Time'] = safe_get(
        '//*[@id="athlete-record"]/div[2]/div/div/section/ul/li[2]/article/div[2]/div[2]/div[2]/div[2]')

    filename = f"{fighter_slug.replace('-', '_')}.json"

    with open(filename, 'w', encoding='utf-8') as f:
        for key, value in fighter_data.items():
            if key in ('Last Fight', 'Second Fight'):
                f.write("\n")
            f.write(f"{key}: {value}\n")

driver.quit()
