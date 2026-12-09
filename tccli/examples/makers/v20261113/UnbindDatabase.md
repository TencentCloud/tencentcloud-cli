**Example 1: 解绑数据库**

解除数据库和项目的绑定。

Input: 

```
tccli makers UnbindDatabase --cli-unfold-argument  \
    --ZoneId zone-sd*****se23 \
    --DatabaseId makers-xf*****zu \
    --ProjectId makers-cs*****dc
```

Output: 
```
{
    "Response": {
        "BindingId": "pgbind-vi*****4k",
        "DatabaseId": "makers-xf*****zu",
        "ProjectId": "makers-cs*****dc",
        "RequestId": "00000000-0000-4000-8000-000000000001"
    }
}
```

