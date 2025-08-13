import boto3

session = boto3.session.Session(profile_name="user-uv")
ec2_resource = session.resource("ec2")

for instance in ec2_resource.instances.all():
    if instance.state['Name'] == "running":
        for name in instance.tags:
            print(f"InstanceId: {instance.instance_id}, state: {instance.state['Name']}, Name: {name['Value']}, Type: {instance.instance_type}, public IP: {instance.public_ip_address}")
    else:
        pass