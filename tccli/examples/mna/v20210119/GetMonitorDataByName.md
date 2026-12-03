**Example 1: 根据DeviceName（test0916）获取监控数据文件下载链接**



Input: 

```
tccli mna GetMonitorDataByName --cli-unfold-argument  \
    --DeviceName test0916 \
    --BeginTime 1757865600 \
    --EndTime 1758544927
```

Output: 
```
{
    "Response": {
        "FilePath": "https:***************6*****s.****ha*g******q*l*u*.****statist***/t*st09*6-**2*********0****A00*2025************3****xl**",
        "RequestId": "999228ed-2113-4431-8162-de82508419fd"
    }
}
```

