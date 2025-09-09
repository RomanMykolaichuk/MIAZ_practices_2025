````markdown
# Ukrinform News Scraper
## Опис
Цей скрипт призначений для автоматичного збору останніх новин з головної сторінки [Ukrinform](https://www.ukrinform.ua/). З кожної новини витягується: - час публікації (`span.newsline-time`) - заголовок з атрибута `title` у тегу `<a>` - посилання на повний текст новини. Зібрані дані зберігаються у CSV-файл `news_titles.csv`.
## Використані технології
- [Python 3](https://www.python.org/) - [Requests](https://pypi.org/project/requests/) - [BeautifulSoup4](https://pypi.org/project/beautifulsoup4/)
## Як запустити
1. Клонувати або завантажити репозиторій. 2. Встановити залежності:  
```bash
pip install requests beautifulsoup4
````

3. Запустити скрипт:

```bash
python scraper.py
```

4. Після виконання у поточній папці з’явиться файл:

```
news_titles.csv
```

## Приклад виводу у CSV

```
time,title,url
10:52,09.Sep.2025 У Херсоні після артударів РФ на місці ринку лишилося згарище,https://www.ukrinform.ua/rubric-regions/4034441-u-hersoni-...
10:45,09.Sep.2025 ЗСУ відбили атаку на Покровському напрямку,https://www.ukrinform.ua/rubric-ato/4034439-zsu-vidbili-...
```

