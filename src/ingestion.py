def read_logs(file_path):
    
    logs = []

    with open(file_path, "r") as file:
        for line in file:
            logs.append(line.strip())

    return logs