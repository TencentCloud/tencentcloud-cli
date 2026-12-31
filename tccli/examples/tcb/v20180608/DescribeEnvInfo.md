**Example 1: 根据环境ID查询环境信息**



Input: 

```
tccli tcb DescribeEnvInfo --cli-unfold-argument  \
    --EnvId tokenhub-d0gjajnrw73fd6c35
```

Output: 
```
{
    "Response": {
        "EnvInfo": {
            "CircleEndTime": "2026-06-07 23:59:59"
        },
        "RequestId": "048dc7d7-fa7d-4007-bcc2-e6fb675bd763"
    }
}
```

