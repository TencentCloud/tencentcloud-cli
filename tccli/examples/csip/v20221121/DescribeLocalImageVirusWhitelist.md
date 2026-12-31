**Example 1: 查询本地镜像木马白名单**



Input: 

```
tccli csip DescribeLocalImageVirusWhitelist --cli-unfold-argument  \
    --Filter.Limit 20 \
    --Filter.Offset 0
```

Output: 
```
{
    "Response": {
        "TotalCount": 1,
        "WhiteList": [
            {
                "Md5": "5bcda72998b2a1193b5c213b17cfc7fd",
                "Name": "specimen_5bcda72998b2a1193b5c213b17cfc7fd",
                "OwnerAccountName": "cwp****",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "Remark": "详情加白",
                "RuleId": 20,
                "Scope": 1,
                "Status": 1,
                "UpdateTime": "2026-11-26T16:12:29+08:00"
            }
        ],
        "RequestId": "15bafa24-831a-448a-be44-0b4d2fe22384"
    }
}
```

