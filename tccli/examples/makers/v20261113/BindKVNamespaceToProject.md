**Example 1: 将 KV 命名空间绑定到项目**



Input: 

```
tccli makers BindKVNamespaceToProject --cli-unfold-argument  \
    --ZoneId zone-3******04hz8 \
    --NamespaceId pns-i0*****im6s8 \
    --ProjectId makers-******vmdfmg \
    --VarName CAPI_KV_TEST
```

Output: 
```
{
    "Response": {
        "RequestId": "9d203074-0a89-4a42-8d6e-c19ea8a35b33"
    }
}
```

