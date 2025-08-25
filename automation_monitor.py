import time
import json
import logging
import random
from prometheus_client import start_http_server, Counter, Gauge

# Setup structured logging
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger("automation_monitor")

# Prometheus metrics
ERROR_COUNT = Counter('automation_errors', 'Number of errors encountered')
UPTIME = Gauge('automation_uptime', 'Uptime of the system in seconds')

def simulate_task():
    """Simulates a task with random failure."""
    if random.random() < 0.2:
        raise Exception("Synthetic failure occurred.")
    return "success"

def main():
    start_http_server(8000)
    start_time = time.time()
    retries = 3

    while True:
        try:
            result = simulate_task()
            logger.info(json.dumps({"event": "task_success", "result": result}))
        except Exception as e:
            ERROR_COUNT.inc()
            logger.error(json.dumps({"event": "task_failure", "error": str(e)}))

            for i in range(retries):
                try:
                    result = simulate_task()
                    logger.info(json.dumps({"event": "task_retry_success", "attempt": i+1}))
                    break
                except Exception as retry_e:
                    logger.warning(json.dumps({"event": "task_retry_failure", "attempt": i+1, "error": str(retry_e)}))
                    time.sleep(1)
            else:
                logger.critical(json.dumps({"event": "task_permanent_failure", "error": str(e)}))
                # Placeholder for Slack/email alert
                logger.critical(json.dumps({"event": "alert_triggered"}))

        # Update uptime metric
        UPTIME.set(time.time() - start_time)
        time.sleep(5)

if __name__ == "__main__":
    main()
