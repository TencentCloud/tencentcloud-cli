**Example 1: 查询 CKafka 路由列表**



Input: 

```
tccli csip DescribeLogAnalysisKafkaRouters --cli-unfold-argument  \
    --RegionId ap-guangzhou \
    --Instance ckafka-7ghz3q2m \
    --CkafkaUin 100012345678 \
    --MemberId mem-**********************1a
```

Output: 
```
{
    "Response": {
        "Data": [
            {
                "AccessMethod": 1,
                "VipList": [
                    {
                        "Vip": "kafka.example.com:9092",
                        "HasPwd": 1,
                        "EnableSSL": 1
                    }
                ]
            },
            {
                "AccessMethod": 2,
                "VipList": []
            },
            {
                "AccessMethod": 4,
                "VipList": []
            }
        ],
        "RequestId": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
    }
}
```

