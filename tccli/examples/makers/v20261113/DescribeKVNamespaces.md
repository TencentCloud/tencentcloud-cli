**Example 1: 查询 KV 命名空间列表**



Input: 

```
tccli makers DescribeKVNamespaces --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --NamespaceId pns-i0*****im6s8 \
    --Name capi-kv-1215a \
    --Offset 0 \
    --Limit 20
```

Output: 
```
{
    "Response": {
        "Namespaces": [
            {
                "Name": "capi-kv-1215a",
                "NamespaceId": "pns-i0*****im6s8"
            }
        ],
        "TotalCount": 1,
        "RequestId": "f47b64ed-b934-475d-b66a-8cd0a70d115c"
    }
}
```

