**Example 1: 查询API Key信息**



Input: 

```
tccli cls DescribeApiKey --cli-unfold-argument  \
    --ApplicationId agent-app-3ca04119-f707-49c9-9d93-b79114c18042 \
    --ApiKeyId 10ad9553-0367-4dc4-a5f9-9bbe18cd37bd
```

Output: 
```
{
    "Response": {
        "ApiKeyId": "10ad9553-0367-4dc4-a5f9-9bbe18cd37bd",
        "ApplicationId": "agent-app-3ca04119-f707-49c9-9d93-b79114c18042",
        "ApiKeyName": "demo-key",
        "Status": 1,
        "ApiKey": "cls_ik_********u***E*****X70Qv4KS9jffz***********-**ZN1i5wo-********************dQp3J8vn4KX0f",
        "SubUin": 100026423096,
        "Region": "ap-guangzhou",
        "LastUsedTime": 1710000000,
        "CreateTime": 1710000000,
        "UpdateTime": 1710000000,
        "RequestId": "92de2157-5971-4d19-b561-9b2587067d0b"
    }
}
```

