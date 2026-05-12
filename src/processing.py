import ray

@ray.remote
def parse_log(log):

    parts = log.split(" ", 2)

    timestamp = parts[0]
    level = parts[1]
    message = parts[2]

    return {
        "timestamp": timestamp,
        "level": level,
        "message": message
    }