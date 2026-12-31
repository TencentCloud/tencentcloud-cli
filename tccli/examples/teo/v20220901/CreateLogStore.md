**Example 1: 创建日志库**

为指定站点创建国内托管规则日志类型的日志库，日志留存时间为 31天。

Input: 

```
tccli teo CreateLogStore --cli-unfold-argument  \
    --ZoneId zone-3qcox8or8ccl \
    --LogType web-attack \
    --Area mainland \
    --RetentionDays 31
```

Output: 
```
{
    "Response": {
        "LogStoreId": "06b54125-f624-421c-b577-dcf12fa077f8",
        "RequestId": "ff696fdb-a8b8-48b3-9556-972e46f1e5b9"
    }
}
```

