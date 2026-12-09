**Example 1: 删除数据库**

删除指定数据库；迁移中不能删除。

Input: 

```
tccli makers DeleteDatabase --cli-unfold-argument  \
    --ZoneId zone-sd*****se23 \
    --DatabaseId makers-xf*****zu
```

Output: 
```
{
    "Response": {
        "DatabaseId": "makers-xf*****zu",
        "Status": "DELETED",
        "RequestId": "00000000-0000-4000-8000-000000000001"
    }
}
```

