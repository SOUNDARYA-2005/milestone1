from ingestion import read_logs
from processing import parse_log
import ray
import time

# start ray cluster
ray.init()

# log file path
log_file = "../logs/sample_logs.txt"

# read logs
logs = read_logs(log_file)

# start timer
start = time.time()

# distribute tasks
futures = [parse_log.remote(log) for log in logs]

# collect results
results = ray.get(futures)

# end timer
end = time.time()

# print parsed logs
for r in results:
    print(r)

# performance metrics
print("Processing Time:", end - start)
print("Total Logs Processed:", len(results))
print("Throughput:", len(results)/(end-start), "logs/sec")