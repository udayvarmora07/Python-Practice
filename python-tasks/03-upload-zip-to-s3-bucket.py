import boto3
import shutil

session = boto3.session.Session(profile_name="user-uv")
s3_client = session.client("s3")

zipped = shutil.make_archive("example_zip_folder", "zip", "/home/uday/week-1-code/StringScrambledGame")

bucket_name = "upload-zip-to-s3-bucket-uv"
s3_bucket_response = s3_client.create_bucket(
    Bucket=bucket_name,
    CreateBucketConfiguration={
        "LocationConstraint": "ap-south-1"
    }
)
print(f"s3_bucket_response: {s3_bucket_response}")

s3_client.upload_file(zipped, bucket_name, "example_zip_folder.zip")
