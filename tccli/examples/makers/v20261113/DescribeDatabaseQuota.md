**Example 1: 查询数据库配额**



Input: 

```
tccli makers DescribeDatabaseQuota --cli-unfold-argument  \
    --ZoneId zone-example
```

Output: 
```
{
    "Response": {
        "Plan": "plan-free",
        "Limit": 2,
        "Used": 0,
        "RequestId": "00000000-0000-0000-0000-000000000000"
    }
}
```

