import boto3
from datetime import datetime

session = boto3.session.Session(profile_name="user-uv")
s3_resource = session.resource("s3")
log_file = "s3-deletion-logs.txt"

for bucket in s3_resource.buckets.all():
    for object in bucket.objects.all():
        day_difference = datetime.now().timestamp() - object.last_modified.timestamp()
    
        if datetime.fromtimestamp(day_difference).day > 0:
            object.delete()
            with open(log_file, "a") as file:
                file.write(f"{bucket.name}'s {object.key} is deleted.\n")
        elif object.key == "example_zip_folder.zip":
            object.delete()
            with open(log_file, "w+") as file:
                file.write(f"{bucket.name}'s {object.key} is deleted.\n")
        else:
            pass