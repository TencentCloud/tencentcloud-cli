**Example 1: 创建环境**

创建环境

Input: 

```
tccli tem CreateEnvironment --cli-unfold-argument  \
    --EnvironmentName demo-env \
    --Description demo environment \
    --K8sVersion 1.16.9 \
    --SubnetIds subnet-xxxxxx \
    --EnableTswTraceService True \
    --SourceChannel 0 \
    --Vpc vpc-1n5javez
```

Output: 
```
{
    "Response": {
        "RequestId": "81f74023-563c-437d-abf7-8139449ef178",
        "Result": "en-xxxx"
    }
}
```

