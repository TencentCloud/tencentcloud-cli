**Example 1: 查询 KV 绑定列表**



Input: 

```
tccli makers DescribeKVBindings --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --NamespaceId pns-i0*****im6s8 \
    --ProjectId makers-******vmdfmg \
    --Offset 0 \
    --Limit 20
```

Output: 
```
{
    "Response": {
        "Bindings": [
            {
                "NamespaceId": "pns-i0*****im6s8",
                "ProjectId": "makers-******vmdfmg",
                "VarName": "CAPI_KV_TEST"
            }
        ],
        "TotalCount": 1,
        "RequestId": "dd635c5e-2b67-4544-9990-cfd7739e7d15"
    }
}
```

