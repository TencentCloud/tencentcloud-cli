**Example 1: 创建实时更新数据库表空间使用量的任务**



Input: 

```
tccli dbbrain CreateTableSpaceDataRefreshTaskV2 --cli-unfold-argument  \
    --Product mysql \
    --TableSchema tc_149 \
    --TableName tc_149 \
    --InstanceId cdb-rgzj2g0s
```

Output: 
```
{
    "Response": {
        "AsyncRequestId": 43581944,
        "RequestId": "dcefe44f-f56d-4152-a823-52944723b47d"
    }
}
```

