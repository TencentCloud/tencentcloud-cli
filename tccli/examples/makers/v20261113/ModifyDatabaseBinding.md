**Example 1: 修改绑定别名**

更新数据库绑定的环境变量前缀。

Input: 

```
tccli makers ModifyDatabaseBinding --cli-unfold-argument  \
    --ZoneId zone-sd*****se23 \
    --DatabaseId makers-xf*****zu \
    --ProjectId makers-cs*****dc \
    --Alias APP_PG
```

Output: 
```
{
    "Response": {
        "BindingId": "pgbind-vi*****4k",
        "DatabaseId": "makers-xf*****zu",
        "ProjectId": "makers-cs*****dc",
        "Alias": "APP_PG",
        "RequestId": "00000000-0000-4000-8000-000000000001"
    }
}
```

