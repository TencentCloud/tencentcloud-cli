**Example 1: 保存 KV 绑定**

示例报文，非线上测试结果。

Input: 

```
tccli makers ModifyPlatformMiddlewareKvBinds --cli-unfold-argument  \
    --ZoneId zone-3v58cyex8op0 \
    --Binds.0.NamespaceId pns-qspxwfvmeak1 \
    --Binds.0.VarName q1
```

Output: 
```
{
    "Response": {
        "Binds": [
            {
                "CreatedOn": "2026-12-30T11:29:48.518Z",
                "Id": "30",
                "ModifiedOn": "2026-12-30T11:29:48.518Z",
                "Namespace": "dfgdfg",
                "NamespaceId": "pns-qspxwfvmeak1",
                "VarName": "q1",
                "ZoneId": "zone-3v58cyex8op0"
            }
        ],
        "RequestId": "2522a0df-552f-4dfb-ae06-b5a58a698057"
    }
}
```

