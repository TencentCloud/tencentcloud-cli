**Example 1: ModifyLogAnalysisKafkaDeliveryConfig**

保存Kafka接入配置及投递规则

Input: 

```
tccli csip ModifyLogAnalysisKafkaDeliveryConfig --cli-unfold-argument  \
    --KafkaConfig.AccessMethod 2 \
    --KafkaConfig.CkafkaUin 100014592178 \
    --KafkaConfig.EnableSSL 1 \
    --KafkaConfig.HasPwd 1 \
    --KafkaConfig.KafkaAddr 21.204.240.3:9608 \
    --KafkaConfig.KafkaId ckafka-o9jk7pdr \
    --KafkaConfig.KafkaName 日志分析测试 \
    --KafkaConfig.Password 8A8D4D04F1B84F5D4C397B4F1A6B497A \
    --KafkaConfig.Region ap-guangzhou \
    --KafkaConfig.UserName ckafka-o9jk7pdr#v_test \
    --MemberId mem-*********************a1a
```

Output: 
```
{
    "Response": {
        "RequestId": "08006941-4293-4ace-9f7e-72e1dc248205"
    }
}
```

