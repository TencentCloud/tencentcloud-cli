**Example 1: 删除日志库**

删除指定站点 ZoneId = zone-3qcox8or8ccl 下的日志库 LogStoreId = 06b54125-f624-421c-b577-dcf12fa077f8 。

Input: 

```
tccli teo DeleteLogStore --cli-unfold-argument  \
    --ZoneId zone-3qcox8or8ccl \
    --LogStoreId 06b54125-f624-421c-b577-dcf12fa077f8
```

Output: 
```
{
    "Response": {
        "RequestId": "bb3af5d4-a8a5-4108-9742-9acc921a8748"
    }
}
```

