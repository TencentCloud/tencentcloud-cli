**Example 1: 查询数据库的项目绑定**



Input: 

```
tccli makers DescribeDatabaseBindings --cli-unfold-argument  \
    --ZoneId zone-example \
    --DatabaseId makers-ab12cd34
```

Output: 
```
{
    "Response": {
        "TotalCount": 0,
        "Bindings": [],
        "RequestId": "00000000-0000-0000-0000-000000000000"
    }
}
```

