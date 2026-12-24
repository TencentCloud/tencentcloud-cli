**Example 1: 查询 CKafka 实例列表**



Input: 

```
tccli csip DescribeLogAnalysisKafkaInstances --cli-unfold-argument  \
    --CkafkaUin 100012345678 \
    --MemberId mem-*******-**************1a
```

Output: 
```
{
    "Response": {
        "Data": [
            {
                "Instance": "ckafka-7ghz3q2m",
                "InstanceName": "日志分析 Kafka",
                "RegionId": "ap-guangzhou"
            }
        ],
        "RequestId": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
    }
}
```

