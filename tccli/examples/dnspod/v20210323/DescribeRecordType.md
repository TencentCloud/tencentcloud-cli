**Example 1: 获取等级允许的记录类型**

 获取等级允许的记录类型

Input: 

```
tccli dnspod DescribeRecordType --cli-unfold-argument  \
    --DomainGrade DP_Expert
```

Output: 
```
{
    "Response": {
        "RequestId": "ab4f1426-ea15-42ea-8183-dc1b44151166",
        "TypeList": [
            "A",
            "CNAME",
            "MX",
            "TXT",
            "AAAA",
            "NS",
            "SPF",
            "SRV",
            "CAA",
            "HTTPS",
            "SVCB",
            "显性URL",
            "隐性URL"
        ]
    }
}
```

