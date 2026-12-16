**Example 1: 修改日志库日志留存时长**

修改指定日志库 LogStoreId = 035d6960-3ee3-4132-9768-57b19f544193 的日志留存天数为 31 天。

Input: 

```
tccli teo ModifyLogStore --cli-unfold-argument  \
    --ZoneId zone-3qcox8or8ccl \
    --LogStoreId 035d6960-3ee3-4132-9768-57b19f544193 \
    --RetentionDays 31
```

Output: 
```
{
    "Response": {
        "RequestId": "0bab6c3c-0732-4615-8164-52ef1a560c9d"
    }
}
```

