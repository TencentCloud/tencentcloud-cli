**Example 1: GetFunction-0819**



Input: 

```
tccli tcb GetFunction --cli-unfold-argument  \
    --EnvId jackvyli-d1g5v7p5e7191af47 \
    --FunctionName jackvylitest7 \
    --Namespace jackvyli-d1g5v7p5e7191af47
```

Output: 
```
{
    "Response": {
        "AddTime": "2026-08-20 10:53:26",
        "AsyncRunEnable": "FALSE",
        "AvailableStatus": "Available",
        "CfsConfig": {
            "CfsInsList": []
        },
        "ClsLogsetId": "b2**********8******b*************a**",
        "ClsTopicId": "122*****-**d***3**-9**4*****c****8e*",
        "CodeInfo": "",
        "CodeResult": "success",
        "CodeSize": 0,
        "DeadLetterConfig": {
            "FilterType": "",
            "Name": "",
            "Type": ""
        },
        "Description": "Hello World",
        "DnsCache": "FALSE",
        "EipConfig": {
            "EipFixed": "TRUE",
            "Eips": []
        },
        "Environment": {
            "Variables": [
                {
                    "Key": "AD",
                    "Value": "BC"
                }
            ]
        },
        "ErrNo": 0,
        "FunctionId": "lam-0qxuqwmn",
        "FunctionName": "jackvylitest7",
        "FunctionVersion": "$LATEST",
        "Handler": "",
        "ImageConfig": {
            "Args": "",
            "Command": "",
            "ContainerImageAccelerate": false,
            "ImageType": "",
            "ImageUri": "",
            "RegistryId": ""
        },
        "InitTimeout": 65,
        "InstallDependency": "TRUE",
        "InstanceConcurrencyConfig": {
            "DynamicEnabled": "",
            "InstanceIsolationEnabled": "",
            "MaxConcurrency": 0,
            "MixNodeConfig": null,
            "SessionConfig": {
                "IdleTimeoutStrategy": "",
                "MaximumConcurrencySessionPerInstance": 0,
                "MaximumIdleTimeInSeconds": 0,
                "MaximumTTLInSeconds": 0,
                "SessionName": "",
                "SessionPath": "",
                "SessionSource": ""
            },
            "Type": ""
        },
        "IntranetConfig": {
            "IpAddress": [],
            "IpFixed": "ENABLE"
        },
        "L5Enable": "FALSE",
        "Layers": [],
        "MemorySize": 256,
        "ModTime": "2026-08-20 10:53:26",
        "Namespace": "c**********d********ae294e31",
        "OnsEnable": "FALSE",
        "ProtocolParams": {
            "WSParams": {
                "IdleTimeOut": 0
            }
        },
        "ProtocolType": "",
        "PublicNetConfig": {
            "EipConfig": {},
            "PublicNetStatus": "ENABLE"
        },
        "Qualifier": "$LATEST",
        "RequestId": "94070739-c916-496b-9e2a-3f93cf69fc9d",
        "Role": "TCB_QcsRole",
        "Runtime": "Nodejs18.15",
        "Status": "Creating",
        "Tags": [],
        "Timeout": 3,
        "TraceEnable": "FALSE",
        "Triggers": [],
        "Type": "HTTP",
        "UseGpu": "FALSE",
        "VpcConfig": {
            "SubnetId": "subnet-2tvkenrt",
            "VpcId": "vpc-3m4f4bhq"
        }
    }
}
```

