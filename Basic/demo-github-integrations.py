import requests

url = f"https://api.github.com/repos/kubernetes/kubernetes/pulls"

response = requests.get(url)
# print(f"Response: {response}")

if response.status_code == 200:
    pull_requests = response.json()
    # print(f"actions: {actions}")
    
    pl_creators = {}
    
    for pull in pull_requests:
        # print(f"pull: {pull}")
        creator = pull['user']['login']
        # print(f"creator: {creator}")
        
        if creator in pl_creators:
            pl_creators[creator]+=1
        else:
            pl_creators[creator]=1
    
    print("PR creators and counts:")
    for creator, count in pl_creators.items():
        print(f"{creator}: {count}")
else:
    print("failed to fetch data.")