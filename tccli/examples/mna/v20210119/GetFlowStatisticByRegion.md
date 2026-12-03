**Example 1: 查询公有云小时粒度数据**



Input: 

```
tccli mna GetFlowStatisticByRegion --cli-unfold-argument  \
    --BeginTime 1793862048 \
    --EndTime 1796281479 \
    --Type 1 \
    --TimeGranularity 1 \
    --GatewayType 0
```

Output: 
```
{
    "Response": {
        "AvgValue": 516218546,
        "MaxValue": 585178380,
        "NetDetails": [
            {
                "Current": 585178380,
                "Time": "1795766400"
            }
        ],
        "TotalValue": 1032437092,
        "RequestId": "f81c4a85-9f5f-4870-adab-89ce118f9ede"
    }
}
```

