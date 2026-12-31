**Example 1: 保存 SPLUNK 投递配置**



Input: 

```
tccli csip ModifyLogAnalysisSplunkDeliveryConfig --cli-unfold-argument  \
    --DeliveryConfigs.0.DeliveryStatus 4 \
    --DeliveryConfigs.0.ErrorInfo  \
    --DeliveryConfigs.0.InstanceId 51c9f8a8-fa87-4b62-98d8-06103154d84b \
    --DeliveryConfigs.0.IsAllSubCategory 0 \
    --DeliveryConfigs.0.LogCategory alert_center \
    --DeliveryConfigs.0.LogSubCategory vul_defence \
    --DeliveryConfigs.0.LogsetId  \
    --DeliveryConfigs.0.LogsetName  \
    --DeliveryConfigs.0.MemberId mem-tencent-54213b157ddf7170 \
    --DeliveryConfigs.0.Product csip_soc \
    --DeliveryConfigs.0.Region  \
    --DeliveryConfigs.0.Switch 0 \
    --DeliveryConfigs.0.TopicId  \
    --DeliveryConfigs.0.TopicName  \
    --DeliveryConfigs.0.Uin 700002653567 \
    --DeliveryConfigs.0.UpdateTime  \
    --MemberId mem-*********************170
```

Output: 
```
{
    "Response": {
        "RequestId": "be8eb761-47d6-47e6-b542-2b26f27e2028"
    }
}
```

