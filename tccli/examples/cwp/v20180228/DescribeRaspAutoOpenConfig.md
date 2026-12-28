**Example 1: 查询应用防护自动配置**



Input: 

```
tccli cwp DescribeRaspAutoOpenConfig --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "Config": {
            "MemShellDefEnable": 1,
            "PerformanceLimitCpu": 90,
            "PerformanceLimitMem": 90,
            "PerformanceLimitMemAmount": 500,
            "SafeInject": 0,
            "VulDefAction": 0,
            "VulDefEnable": 1,
            "VulDefMode": 0
        },
        "ContainerSwitch": 0,
        "HostSwitch": 0,
        "RequestId": "c48902c9-8b96-4ad6-a3cb-2d577e4a0ac3"
    }
}
```

