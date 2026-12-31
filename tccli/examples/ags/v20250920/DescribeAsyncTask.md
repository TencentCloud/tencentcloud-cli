**Example 1: 查询未匹配到的变配任务**

使用任务 ID、任务类型和实例 ID 查询变配任务。没有匹配的任务时，返回 NOT_FOUND。

Input: 

```
tccli ags DescribeAsyncTask --cli-unfold-argument  \
    --TaskId a0f3e761d59a4321bf7e819c033d51caa0f3e761d59a4321bf7e819c033d51ca \
    --TaskType SANDBOX_INSTANCE_RESIZE \
    --ResourceId sdi-abcdefgh
```

Output: 
```
{
    "Response": {
        "TaskStatus": "NOT_FOUND",
        "RequestId": "640f08d0-40c3-4ef4-82ce-61aa9a317600"
    }
}
```

