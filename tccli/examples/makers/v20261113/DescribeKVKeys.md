**Example 1: 分页查询 KV 键名**



Input: 

```
tccli makers DescribeKVKeys --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --NamespaceId pns-i0*****im6s8 \
    --Prefix capi/ \
    --Cursor capi/kv/test \
    --Limit 1
```

Output: 
```
{
    "Response": {
        "Keys": [
            "capi/kv/test2"
        ],
        "NextCursor": "",
        "RequestId": "8875aba0-5591-4ca4-bd77-375d33742d04"
    }
}
```

