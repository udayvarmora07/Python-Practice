from fabric import Connection

def deploy():
    c = Connection(host="13.232.252.53", user="ubuntu", connect_kwargs={"key_filename": "/home/uday/Downloads/test-ec2-rsa.pem"})
    c.run("sudo apt install nginx -y")
    c.run("sudo systemctl start nginx")
