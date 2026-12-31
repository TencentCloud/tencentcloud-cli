**Example 1: 查询日志分析 Splunk 投递配置**



Input: 

```
tccli csip DescribeLogAnalysisSplunkDelivery --cli-unfold-argument  \
    --MemberId mem-tencent-54213b157ddf7170
```

Output: 
```
{
    "Response": {
        "DeliveryConfigs": [
            {
                "DeliveryStatus": 4,
                "ErrorInfo": "",
                "InstanceId": "51c9f8a8-fa87-4b62-98d8-06103154d84b",
                "IsAllSubCategory": 0,
                "LogCategory": "alert_center",
                "LogSubCategory": [
                    "vul_defence"
                ],
                "LogsetId": "",
                "LogsetName": "",
                "Product": "csip_soc",
                "Region": "",
                "Switch": 0,
                "TopicId": "",
                "TopicName": "",
                "UpdateTime": ""
            }
        ],
        "SPLUNKConfig": {
            "AuthType": 1,
            "Az": "",
            "CustomUri": "/services/collector/event",
            "EnableIndexer": 0,
            "HECIp": "119.91.33.128",
            "HECPort": 8088,
            "HECToken": "51c9f8a8-fa87-4b62-98d8-06103154d84b",
            "IndexName": "gululog",
            "InstanceStatus": 1,
            "NetworkType": 2,
            "Region": "ap-guangzhou",
            "SPLUNKUin": "",
            "ServiceType": 1,
            "Source": "gululog",
            "SourceType": "_json",
            "VpcId": "",
            "Zone": ""
        },
        "SourceAppIds": [
            260199972
        ],
        "RequestId": "3bf4e0d6-5636-43da-8c1c-0438d9067a8d"
    }
}
```

