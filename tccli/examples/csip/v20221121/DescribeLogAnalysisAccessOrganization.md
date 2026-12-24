**Example 1: 获取集团成员日志接入配置**



Input: 

```
tccli csip DescribeLogAnalysisAccessOrganization --cli-unfold-argument  \
    --Filter.Limit 10000 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-4bae661b8428da1a
```

Output: 
```
{
    "Response": {
        "LogAccessList": [
            {
                "AppId": 260146485,
                "CloudType": 0,
                "IsSelfBuy": 1,
                "IsShared": 2,
                "JoinType": "create",
                "MemberId": "mem-tencent-4bae661b8428da1a",
                "MigrationPhase": "",
                "NickName": "700002584758",
                "NodeName": "Root",
                "ProductList": [
                    "主机安全"
                ],
                "Uin": "700002584758",
                "Version": "V2"
            }
        ],
        "TotalCount": 9,
        "RequestId": "06091578-b26c-45dc-8b4f-ad271eb4dce8"
    }
}
```

