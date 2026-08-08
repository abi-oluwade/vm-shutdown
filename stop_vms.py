import boto3

def stop_vm():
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
                        'running'
                    ]}
                
            ]
        )
      
    
    ec2 = boto3.resource('ec2')
    

    for reservation in response['Reservations']:
        for instances in reservation['Instances']:
            ec2.Instance(instances['InstanceId']).stop(
                                DryRun=False,
                                Force=True
                            )
            print(instances['InstanceId'] + "has successfully stopped")
    


stop_vm()