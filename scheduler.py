import schedule
import time
from forecast_api import run_etl

schedule.every(1).hours.do(run_etl)

while True:
    schedule.run_pending()
    time.sleep(60)
