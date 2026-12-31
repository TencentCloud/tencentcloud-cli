**Example 1: 修改应用防护自动开启默认配置**



Input: 

```
tccli cwp ModifyRaspAutoOpenConfig --cli-unfold-argument  \
    --HostSwitch 1 \
    --ContainerSwitch 1 \
    --Config.VulDefEnable 1 \
    --Config.VulDefMode 0 \
    --Config.VulDefAction 0 \
    --Config.MemShellDefEnable 1 \
    --Config.SafeInject 0 \
    --Config.PerformanceLimitCpu 90 \
    --Config.PerformanceLimitMem 90 \
    --Config.PerformanceLimitMemAmount 500
```

Output: 
```
{
    "Response": {
        "RequestId": "7bcf3e3a-7b97-4855-a4d4-dfdd77b6b38c"
    }
}
```

