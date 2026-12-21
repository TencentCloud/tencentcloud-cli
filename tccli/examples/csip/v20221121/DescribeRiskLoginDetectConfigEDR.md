**Example 1: 查询异常登陆配置**



Input: 

```
tccli csip DescribeRiskLoginDetectConfigEDR --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "AutoLearnEnable": 1,
        "ExcludeQuuids": [],
        "IsDefault": false,
        "ModifyTime": "2026-09-16T16:29:33+08:00",
        "OffWorkTimeEnable": 1,
        "OffWorkTimeLevel": 1,
        "OverseasIPEnable": 1,
        "OverseasIPLevel": 1,
        "Quuids": [],
        "Scope": 1,
        "TagIds": [],
        "UnusualAreaEnable": 1,
        "UnusualAreaLevel": 1,
        "WorkDays": "1,2,3,4,5",
        "WorkTimeEnd": "18:00",
        "WorkTimeStart": "08:00",
        "RequestId": "289a4b2e-7d60-40ea-bd07-516b3f77dadd"
    }
}
```

