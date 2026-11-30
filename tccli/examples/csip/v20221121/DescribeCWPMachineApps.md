**Example 1: 1**



Input: 

```
tccli csip DescribeCWPMachineApps --cli-unfold-argument  \
    --MemberId mem-a01 \
    --Filter.Limit 1 \
    --InstanceId ins-4ty8h8gy
```

Output: 
```
{
    "Response": {
        "Apps": [
            {
                "BinPath": "/usr/lib/jvm/java-1.8.0-openjdk-1.8.0.412.b08-1.el7_9.x86_64/jre/bin/java",
                "ConfigPath": "/usr/share/tomcat/conf/server.xml",
                "Desc": "Tomcat 服务器是一个免费的开放源代码的Web 应用服务器，属于轻量级应用服务器，在中小型系统和并发访问用户不是很多的场合下被普遍使用，是开发和调试JSP 程序的首选",
                "FirstTime": 1780470098,
                "IsNew": 0,
                "MachineInfo": {
                    "AppId": 260199982,
                    "InstanceId": "ins-4ty8h8gy",
                    "InstanceName": "change_centos_tat_no_agent",
                    "OsInfo": "CentOS 7.8 64位",
                    "PrivateIP": "172.16.16.4",
                    "Quuid": "62740df1-aaaf-4787-a0aa-d3ddd72c635a",
                    "WanIp": ""
                },
                "Name": "Tomcat",
                "ProcessCount": 1,
                "Type": "7",
                "UpdateTime": 1780902825,
                "Version": "7.0.76"
            }
        ],
        "Total": 7,
        "RequestId": "52dc0cf2-d944-43d5-ab3f-72aed8eff38c"
    }
}
```

