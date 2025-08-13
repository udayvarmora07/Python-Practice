import boto3
import boto3.session

session = boto3.session.Session(profile_name="user-uv")
ec2_client=session.client("ec2")

vpc_response = ec2_client.create_vpc(
    CidrBlock="12.0.0.0/16",
    TagSpecifications=[
        {
            "ResourceType": "vpc",
            "Tags": [
                {
                    "Key": "Name",
                    "Value": "test-vpc-uv"
                }
            ]
        }
    ],
    InstanceTenancy="default"
)
# print(vpc_response)
vpc_id=vpc_response["Vpc"]["VpcId"]

internat_gateway_response = ec2_client.create_internet_gateway(
    TagSpecifications=[
        {
            "ResourceType": "internet-gateway",
            "Tags": [{
                "Key": "Name",
                "Value": "test-igw-uv"
            }]
        }
    ]
)
internat_gateway_id = internat_gateway_response["InternetGateway"]["InternetGatewayId"]

ec2_client.attach_internet_gateway(
    InternetGatewayId=internat_gateway_id,
    VpcId=vpc_id
)

public_subnet_1a_response = ec2_client.create_subnet(
    VpcId=vpc_id,
    CidrBlock="12.0.1.0/24",
    AvailabilityZone="ap-south-1a",
    TagSpecifications=[
        {
            "ResourceType": "subnet",
            "Tags": [
                {
                    "Key": "Name",
                    "Value": "test-public-subnet-1a"
                }
            ]
        }
    ]
)

public_subnet_1b_response = ec2_client.create_subnet(
    VpcId=vpc_id,
    CidrBlock="12.0.2.0/24",
    AvailabilityZone="ap-south-1b",
    TagSpecifications=[
        {
            "ResourceType": "subnet",
            "Tags": [
                {
                    "Key": "Name",
                    "Value": "test-public-subnet-1b"
                }
            ]
        }
    ]
)

private_subnet_1a_response = ec2_client.create_subnet(
    CidrBlock="12.0.3.0/24",
    VpcId=vpc_id,
    AvailabilityZone="ap-south-1a",
    TagSpecifications=[
        {
            "ResourceType": "subnet",
            "Tags": [
                {
                    "Key": "Name",
                    "Value": "test-private-subnet-1a"
                }
            ]
        }
    ]
)

private_subnet_1b_response = ec2_client.create_subnet(
    CidrBlock="12.0.4.0/24",
    VpcId=vpc_id,
    AvailabilityZone="ap-south-1b",
    TagSpecifications=[
        {
            "ResourceType": "subnet",
            "Tags": [
                {
                    "Key": "Name",
                    "Value": "test-private-subnet-1b"
                }
            ]
        }
    ]
)

public_rt_response = ec2_client.create_route_table(
    VpcId=vpc_id,
    TagSpecifications=[
        {
            "ResourceType": "route-table",
            "Tags": [
                {
                    "Key": "Name",
                    "Value": "public-rt"
                }
            ]
        }
    ]
)
public_rt_id = public_rt_response["RouteTable"]["RouteTableId"]

ec2_client.associate_route_table(
    GatewayId=internat_gateway_id,
    RouteTableId=public_rt_id
)
ec2_client.associate_route_table(
    RouteTableId=public_rt_id,
    SubnetId=public_subnet_1a_response["Subnet"]["SubnetId"]
)
ec2_client.associate_route_table(
    RouteTableId=public_rt_id,
    SubnetId=public_subnet_1b_response["Subnet"]["SubnetId"]
)