**Example 1: DescribeLogAnalysisKafkaDelivery**

查询Kafka日志投递配置（嵌套形状）

Input: 

```
tccli csip DescribeLogAnalysisKafkaDelivery --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "DeliveryCategories": [
            {
                "DeliveryStatus": 0,
                "LogCategory": "alert_center",
                "Product": "csip_soc",
                "RuleGroups": [],
                "Switch": 0
            }
        ],
        "RequestId": "f0f8f689-d036-4ed4-829b-de894e153b55"
    }
}
```

