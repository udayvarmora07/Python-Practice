import boto3
import boto3.session

session = boto3.session.Session(profile_name="user-uv")
def get_aws_billing():
    ce = session.client("ce")
    response = ce.get_cost_and_usage(
        TimePeriod={ "Start": "2025-06-01", "End": "2025-06-30" },
        Granularity="MONTHLY",
        Metrics=["BlendedCost"]
    )
    return response

print(get_aws_billing())