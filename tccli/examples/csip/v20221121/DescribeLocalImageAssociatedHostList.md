**Example 1: 查询本地镜像关联主机资产列表**



Input: 

```
tccli csip DescribeLocalImageAssociatedHostList --cli-unfold-argument  \
    --Filter.Limit 20 \
    --Filter.Offset 0 \
    --Id 1089089 \
    --MemberId mem-tencent-54213b157ddf7170
```

Output: 
```
{
    "Response": {
        "HostList": [
            {
                "AgentStatus": "ONLINE",
                "HostName": "k8s-master",
                "InnerIp": "172.16.0.3",
                "InstanceID": "ins-p3tlsdag",
                "InstanceState": "RUNNING",
                "OwnerAccountName": "管****************t",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "PublicIp": "109.244.101.230",
                "QUuid": "9688eda8-789a-4e78-9f81-0e59876c157d",
                "Uuid": "5a0ea074-c373-4d2e-82db-a8d293b09984"
            }
        ],
        "TotalCount": 1,
        "RequestId": "ec884cae-ee4e-42f8-a629-b480b2f6fef4"
    }
}
```

