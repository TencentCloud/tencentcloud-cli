**Example 1: 查询API Key信息列表**



Input: 

```
tccli cls DescribeApiKeys --cli-unfold-argument  \
    --ApplicationId agent-app-3ca04119-f707-49c9-9d93-b79114c18042 \
    --Offset 0 \
    --Limit 20
```

Output: 
```
{
    "Response": {
        "TotalCount": 1,
        "ApiKeys": [
            {
                "ApiKeyId": "10ad9553-0367-4dc4-a5f9-9bbe18cd37bd",
                "ApplicationId": "agent-app-3ca04119-f707-49c9-9d93-b79114c18042",
                "ApiKeyName": "demo-key",
                "Status": 1,
                "ApiKey": "cls_ik_0ji0eqlu***",
                "SubUin": 100026423096,
                "Region": "ap-guangzhou",
                "LastUsedTime": 1710000000,
                "CreateTime": 1710000000,
                "UpdateTime": 1710000000
            }
        ],
        "RequestId": "92de2157-5971-4d19-b561-9b2587067d0b"
    }
}
```

