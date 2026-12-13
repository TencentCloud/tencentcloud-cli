**Example 1: 获取凭据详细信息**

查询指定凭据的详细信息。

Input: 

```
tccli ssm DescribeSecret --cli-unfold-argument  \
    --SecretName td-c-frank
```

Output: 
```
{
    "Response": {
        "AccountInfoList": [
            {
                "AccountName": "frank1",
                "Host": [
                    "%"
                ],
                "Version": "SSM_Previous"
            }
        ],
        "AdditionalConfig": "{\"rotation_pair_created\":true,\"ssm_account_hosts\":[{\"UserName\":\"frank1\",\"Hosts\":[\"%\"]},{\"UserName\":\"frank1_r\",\"Hosts\":[\"%\"]}]}",
        "AssociatedInstanceIDs": [],
        "CreateTime": 1790565726,
        "CreateUin": 700002780311,
        "CreateUinString": "700002780311",
        "DeleteTime": 0,
        "Description": "",
        "EncryptSwitching": false,
        "EncryptType": 0,
        "KmsKeyId": "24ee521f-7b43-11f1-9307-525400ea6ff1",
        "NextRotationTime": "2026-12-27",
        "Owner": {
            "AccountAppID": "260210396",
            "AccountName": "frankstarye",
            "AccountUin": "700002780311"
        },
        "ProductName": "Mysql",
        "ProjectID": 0,
        "ResourceID": "cdb-45ot3ksn",
        "ResourceName": "",
        "RotationFrequency": 30,
        "RotationStatus": true,
        "SecretName": "td-c-frank",
        "SecretType": 1,
        "Status": "Enabled",
        "TargetUin": 0,
        "TargetUinString": "0",
        "RequestId": "5b68e557-d6e3-4c46-89dc-1f550e0f85cc"
    }
}
```

