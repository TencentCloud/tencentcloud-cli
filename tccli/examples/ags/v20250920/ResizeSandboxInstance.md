**Example 1: 调整沙箱实例规格**

将运行中的自定义沙箱实例调整为 2 核 4 GiB。变配会中断进程，受理后可用返回的 ResizeTaskId 调用 DescribeAsyncTask 查询结果。

Input: 

```
tccli ags ResizeSandboxInstance --cli-unfold-argument  \
    --InstanceId uckdbcg535dqrbvehifpmp4a5sft63y7wapxlb7t \
    --Resources.CPU 2 \
    --Resources.Memory 4Gi \
    --PreserveMemory False \
    --ClientToken resize-example-001
```

Output: 
```
{
    "Response": {
        "ResizeTaskId": "resize-e392af8f-2d61-8ae8-bb74-71e584ba98e2",
        "RequestId": "38259606-f677-4f83-a4c1-d02b1abfac2d"
    }
}
```

