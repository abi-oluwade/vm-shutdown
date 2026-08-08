import boto3

def start_vm():
    client = boto3.client('ec2')
    response = client.describe_instances(
                Filters=[
                    {
                        'Name': 'tag:Env',
                        'Values': [
                            'Sand'
                        ]},
                        {'Name': 'instance-state-name',
                        'Values': [
                            'stopped'
                        ]}
                ]
            )
               
    ec2 = boto3.resource('ec2')
        
    for reservation in response['Reservations']:
            for instances in reservation['Instances']:
                ec2.Instance(instances['InstanceId']).start(
                                    DryRun=False
                                )

                print(instances['InstanceId'] + "has successfully started")

start_vm()
