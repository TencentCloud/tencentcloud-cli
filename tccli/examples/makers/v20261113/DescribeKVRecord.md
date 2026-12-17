**Example 1: 查询 KV 记录**



Input: 

```
tccli makers DescribeKVRecord --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --NamespaceId pns-i0*****im6s8 \
    --Key capi/kv/test
```

Output: 
```
{
    "Response": {
        "Found": true,
        "Value": "hello-kv",
        "RequestId": "8ab04e70-3846-4186-8216-aac8d8527ca1"
    }
}
```

