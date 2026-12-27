**Example 1: DescribeLogAnalysisCLSDelivery**

查询CLS日志投递配置（嵌套形状）

Input: 

```
tccli csip DescribeLogAnalysisCLSDelivery --cli-unfold-argument  \
    --MemberId mem-tencent-4bae661b8428da1a
```

Output: 
```
{
    "Response": {
        "CLSConfig": {
            "AppId": "",
            "MemberId": "",
            "Region": "",
            "Uin": "700002584758"
        },
        "DeliveryCategories": [
            {
                "DeliveryStatus": 4,
                "LogCategory": "alert_center",
                "Product": "csip_soc",
                "RuleGroups": [
                    {
                        "DeliveryStatus": 4,
                        "ErrorInfo": "",
                        "InstanceId": "csip_55554ec2d8f7e5f039b4600d4eaaea82",
                        "IsAllSubCategory": 0,
                        "LogSubCategory": [
                            "reverse_shell"
                        ],
                        "LogsetId": "0400bdc1-92dc-43d8-a780-980ed3177556",
                        "LogsetName": "gulu5",
                        "Region": "ap-guangzhou",
                        "TopicId": "cf3be464-ced8-463a-824b-519d77c8ac66",
                        "TopicName": "组合2",
                        "UpdateTime": "2026-09-03T17:23:40+08:00"
                    }
                ],
                "Switch": 0
            }
        ],
        "SourceAppIds": [
            260208778
        ],
        "TotalCount": 71,
        "RequestId": "d132f82e-3942-4086-bbde-264aa0e25b3b"
    }
}
```

