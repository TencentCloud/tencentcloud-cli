**Example 1: 获取环境状态**

获取环境状态

Input: 

```
tccli tem DescribeEnvironmentStatus --cli-unfold-argument  \
    --EnvironmentIds en-xxxxxx \
    --SourceChannel 0
```

Output: 
```
{
    "Response": {
        "RequestId": "81f74023-563c-437d-abf7-8139449ef178",
        "Result": [
            {
                "EnvironmentId": "en-xxxxxx",
                "EnvironmentName": "en-name-xxx",
                "ClusterId": "cls-xxxxxx",
                "ClusterStatus": "running",
                "EnvironmentStartingStatus": {
                    "ApplicationNumNeedToStart": 0,
                    "StartedApplicationNum": 0,
                    "StartFailedApplicationNum": 0
                },
                "EnvironmentStoppingStatus": {
                    "ApplicationNumNeedToStop": 0,
                    "StoppedApplicationNum": 0,
                    "StopFailedApplicationNum": 0
                }
            }
        ]
    }
}
```

