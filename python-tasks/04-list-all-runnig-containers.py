import docker
import time

client = docker.from_env()

def calculate_cpu_percentage(prev, curr):
    cpu_delta = curr["cpu_stats"]["cpu_usage"]["total_usage"] - prev["cpu_stats"]["cpu_usage"]["total_usage"]
    if "system_cpu_usage" in curr["cpu_stats"] and "online_cpus" in curr["cpu_stats"]:
        system_delta = curr["cpu_stats"]["system_cpu_usage"] - prev["cpu_stats"]["system_cpu_usage"]
        online_cpus = curr["cpu_stats"].get("online_cpus", 1)
        if cpu_delta > 0 and system_delta > 0:
            cpu_percentage = (cpu_delta / system_delta) * online_cpus * 100.0
            return round(cpu_percentage, 2)
        else:
            pass
    else:
        return 0.0

for container in client.containers.list(all=True):
    prev = container.stats(stream=False)
    time.sleep(1)
    curr = container.stats(stream=False)
    cpu_percentage = calculate_cpu_percentage(prev, curr)
    
    if cpu_percentage > 50:
        print(f"CPU Usage is high of {container.name}")
    
    mem_usage = curr["memory_stats"].get("usage", 0)
    mem_limit = curr["memory_stats"].get("limit", 1)
    mem_usage_mb = round((mem_usage / (1024*1024)), 2)
    mem_limit_mb = round((mem_limit / (1024*1024)), 2)
    
    print(f"Container Name: {container.name}, CPU: {cpu_percentage}%, memory-usage: {mem_usage_mb}")
