**Example 1: 查询 CKafka Topic 列表**



Input: 

```
tccli csip DescribeLogAnalysisKafkaTopics --cli-unfold-argument  \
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
                "TopicId": "topic-7ghz3q2m",
                "TopicName": "security-events"
            }
        ],
        "RequestId": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
    }
}
```

