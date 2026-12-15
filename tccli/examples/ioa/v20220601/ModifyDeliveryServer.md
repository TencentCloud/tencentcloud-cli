**Example 1: 示例1**



Input: 

```
tccli ioa ModifyDeliveryServer --cli-unfold-argument  \
    --Data.ID 2395 \
    --Data.Name dfa \
    --Data.Description  \
    --Data.TargetSyslogAddress  \
    --Data.TargetSyslogProtocol tcp \
    --Data.TargetSyslogPort 601 \
    --Data.SyslogFacility  \
    --Data.TargetKafkaAddress 10.0.0.1 \
    --Data.TargetKafkaTopic t \
    --Data.KafkaVersion 2.2.2 \
    --Data.KafkaSaslUserName 11 \
    --Data.KafkaSaslPassword your_password \
    --Data.TargetHttpTimeout 10 \
    --Data.KafkaSSLEnable False \
    --Data.SSLSkipVerify False \
    --Data.ConnectorGroupId  \
    --Data.Type 2 \
    --Data.TargetHttpUrl 
```

Output: 
```
{
    "Response": {
        "Data": {
            "ID": 2395
        },
        "RequestId": "b458bf94-563a-4a69-bc21-5f760e92e1d6"
    }
}
```

