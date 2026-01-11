import pandas as pd
import requests
import datetime
import time
import logging
import os
import dotenv


dotenv.load_dotenv()

logger = logging.getLogger(__name__)
logging.basicConfig(filename='weather.log', level=logging.INFO)
data = {'date':[], 'temp_min':[], 'temp_max': [], 'temp_after':[], 'temp_night':[], 'temp_midnight':[], 'temp_morning': []}

with open("year.txt") as file:
    year = file.readline()

year = int(year)
logger.info(f"{datetime.datetime.today()} - Found year {year}")

appid=os.environ["APP_ID"]
period = datetime.date(year, 1, 1)

# iterate through days in a year to write entries into dictionary
while period.year < year + 1:
    period_to_str = (period.strftime('%Y-%m-%d'))
    response = response = requests.get(f"https://api.openweathermap.org/data/3.0/onecall/day_summary?lat=49.9923181&lon=36.2310146&date={period_to_str}&appid={appid}&units=metric")
    try:
        data['date'].append(period_to_str)
        temp_data = response.json()['temperature']
        data['temp_max'].append(temp_data['max'])
        data['temp_min'].append(temp_data['min'])
        data['temp_after'].append(temp_data['afternoon'])
        data['temp_night'].append(temp_data['night'])
        data['temp_midnight'].append(temp_data['evening'])
        data['temp_morning'].append(temp_data['morning'])
    except Exception as e:
        logger.error(f"{datetime.datetime.today()}- Something went wrong")
        logger.error(f"{datetime.datetime.today()}- {e}")
        break
    period += datetime.timedelta(days=1)
    time.sleep(10)


df = pd.DataFrame.from_dict(data)


filename = f"weather_{year}.csv"
df.to_csv(filename)
logger.info(f"{datetime.datetime.today()} - Wrote current year data to {filename}")

#df.to_csv("weather.csv")
df.to_csv("weather.csv", mode='a', header=False)
logger.info(f"{datetime.datetime.today()} - Added current year's data to weather.csv ")

year += 1
with open('year.txt','w') as file:
    file.write(str(year))

logger.info(f"{datetime.datetime.today()} - All tasks completed")
