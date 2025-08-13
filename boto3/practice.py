# import boto3
# import boto3.session

# session = boto3.session.Session(profile_name="user-uv")
# ec2 = session.resource("ec2")

# for instance in ec2.instances.all():
#     print(f"InstanceId: {instance.id}, InstanceState: {instance.state}")

# ------------------------------------------------------

# import boto3
# import boto3.session

# session = boto3.session.Session(profile_name="user-uv")
# ec2 = session.resource("ec2")
# instance = ec2.Instance("i-0b3f6e3c59b6a9b7c")

# for tag in instance.tags:
#     if tag["Key"] == "Name":
#         name = tag["Value"]
#         break
#     else:
#         name = "name tag not found"

# print(f"Instance Name: {name}")

# -------------------------------------------------------------------

# import boto3
# import boto3.session

# session = boto3.session.Session(profile_name="user-uv")
# s3 = session.client("s3")
# bucket_list = s3.list_buckets()
# print(f"Bucket list: {bucket_list['Buckets']}")

# count = 0
# for bucket in bucket_list["Buckets"]:
#     count+=1

# print(f"Buckets count: {count}")

# # s3.upload_file("/home/uday/week-1-code/StringScrambledGame/index.html", "test-boto3-bucket-uv", "index.html")

# # s3_resource = session.resource("s3")
# # bucket = s3_resource.Bucket("test-boto3-bucket-uv")
# # for object in bucket.objects.all():
# #     print(object.key)

# objects = s3.list_objects_v2(Bucket="test-boto3-bucket-uv")

# for obj in objects['Contents']:
#     print(f"Objects: {obj['Key']}")

# ---------------------------------------------------------------------

import boto3
import boto3.session

session = boto3.session.Session(profile_name="user-uv")
ec2_client = session.client("ec2")
s3_client = session.client("s3")

responses = ec2_client.describe_instances()
# print(f"response: {responses}")

for reservations in responses["Reservations"]:
    for instance in reservations["Instances"]: 
        ec2_client.terminate_instances(InstanceIds=[instance["InstanceId"]])

print("Done")