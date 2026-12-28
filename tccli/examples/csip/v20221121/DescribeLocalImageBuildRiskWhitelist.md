**Example 1: 查询本地镜像构建指令风险白名单**



Input: 

```
tccli csip DescribeLocalImageBuildRiskWhitelist --cli-unfold-argument  \
    --Filter.Limit 20 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-54213b157ddf7170
```

Output: 
```
{
    "Response": {
        "TotalCount": 20,
        "WhiteList": [
            {
                "BuildRuleId": 26,
                "Name": "最终 USER 应为非 Root 用户",
                "OwnerAccountName": "TC_CSIP_*************",
                "OwnerAppId": 1370000000,
                "OwnerUin": "70000*******",
                "Remark": "",
                "RuleId": 56,
                "Scope": 1,
                "Status": 0,
                "UpdateTime": "2026-12-07T21:15:53+08:00"
            }
        ],
        "RequestId": "bc2bd238-8140-47f6-a0ea-c299af3f3531"
    }
}
```

