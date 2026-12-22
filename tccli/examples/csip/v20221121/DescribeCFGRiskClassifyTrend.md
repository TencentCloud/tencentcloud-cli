**Example 1: 云资源配置检测处置分类趋势**



Input: 

```
tccli csip DescribeCFGRiskClassifyTrend --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "ClassifyTrendList": [
            {
                "Classify": "emergency",
                "ClassifyName": "紧急风险治理",
                "TrendList": [
                    {
                        "Date": "2026-10-12",
                        "RiskCount": 0
                    }
                ]
            }
        ],
        "RequestId": "3e13241e-a961-49f8-8830-9509c05ac0f6"
    }
}
```

