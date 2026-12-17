**Example 1: 写入 KV 记录**



Input: 

```
tccli makers PutKVRecord --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --NamespaceId pns-i0*****im6s8 \
    --Key capi/kv/test2 \
    --Value second-kv
```

Output: 
```
{
    "Response": {
        "RequestId": "e9421105-76b5-4871-a056-f40ef9743f1e"
    }
}
```

