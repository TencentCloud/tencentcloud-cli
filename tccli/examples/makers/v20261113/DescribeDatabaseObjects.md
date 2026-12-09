**Example 1: 查询数据库对象**



Input: 

```
tccli makers DescribeDatabaseObjects --cli-unfold-argument  \
    --ZoneId zone-example \
    --DatabaseId makers-ab12cd34
```

Output: 
```
{
    "Response": {
        "DatabaseId": "makers-ab12cd34",
        "Tables": [
            {
                "Name": "posts",
                "Type": "BASE TABLE"
            }
        ],
        "RequestId": "00000000-0000-0000-0000-000000000000"
    }
}
```

