**Example 1: 执行带绑定参数的查询**

使用 ADMIN 执行一条只读 SQL；绑定值是 JSON 数组字符串。

Input: 

```
tccli makers ExecuteDatabaseStatement --cli-unfold-argument  \
    --ZoneId zone-sd*****se23 \
    --DatabaseId makers-kb*****xk \
    --Scope ADMIN \
    --SQL SELECT $1::int AS value \
    --Parameters [1]
```

Output: 
```
{
    "Response": {
        "DatabaseId": "makers-kb*****xk",
        "Scope": "ADMIN",
        "Command": "SELECT",
        "RowCount": 1,
        "Rows": "[{\"value\":1}]",
        "Truncated": false,
        "Results": "[{\"Command\":\"SELECT\",\"RowCount\":1,\"Rows\":[{\"value\":1}],\"Truncated\":false}]",
        "RequestId": "00000000-0000-4000-8000-000000000001"
    }
}
```

