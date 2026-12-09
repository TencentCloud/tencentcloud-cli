**Example 1: 绑定数据库**

将 READY 数据库绑定到同一站点的项目。

Input: 

```
tccli makers BindDatabase --cli-unfold-argument  \
    --ZoneId zone-sd*****se23 \
    --DatabaseId makers-xf*****zu \
    --ProjectId makers-cs*****dc \
    --Alias MY_PG
```

Output: 
```
{
    "Response": {
        "BindingId": "pgbind-vi*****4k",
        "DatabaseId": "makers-xf*****zu",
        "ProjectId": "makers-cs*****dc",
        "Alias": "MY_PG",
        "CreatedOn": "2025-01-15T08:00:00.000Z",
        "RequestId": "00000000-0000-4000-8000-000000000001"
    }
}
```

