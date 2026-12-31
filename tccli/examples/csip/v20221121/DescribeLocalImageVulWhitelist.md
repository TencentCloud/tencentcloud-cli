**Example 1: 查询本地镜像漏洞白名单**



Input: 

```
tccli csip DescribeLocalImageVulWhitelist --cli-unfold-argument  \
    --Filter.Limit 100 \
    --Filter.Offset 0 \
    --MemberId mem-tencent-0d116f33cfd9e503
```

Output: 
```
{
    "Response": {
        "TotalCount": 345,
        "WhiteList": [
            {
                "OwnerAccountName": "多*****员",
                "OwnerAppId": 260000000,
                "OwnerUin": "70000*******",
                "PocId": "TVD-2016-17163",
                "Remark": "",
                "RuleId": 346,
                "Scope": 1,
                "Status": 1,
                "UpdateTime": "2026-11-26T17:48:15+08:00",
                "VulName": "libxml2 跨站脚本漏洞(CVE-2016-3709)"
            }
        ],
        "RequestId": "fbeeb5ba-8f67-4dd3-a07c-ec0463d75652"
    }
}
```

