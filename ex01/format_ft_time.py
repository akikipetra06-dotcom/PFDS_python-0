import time
import datetime

seconds = time.time()
timestamp = datetime.datetime.now().strftime("%b %d %Y")
print(f"Seconds since January 1, 1970: {seconds:,.4f} or "
      + f"{seconds:.2e} in scientific numbers")
print(timestamp)
