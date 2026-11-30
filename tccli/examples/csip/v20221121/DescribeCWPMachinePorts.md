**Example 1: 1**



Input: 

```
tccli csip DescribeCWPMachinePorts --cli-unfold-argument  \
    --MemberId mem-a01 \
    --Filter.Limit 1 \
    --InstanceId ins-4ty8h8gy
```

Output: 
```
{
    "Response": {
        "MachinePorts": [
            {
                "BindIp": "::",
                "FirstTime": 1780470099,
                "GroupName": "tomcat",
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
                "Md5": "c75df552ae482fb4a534369321cbde58",
                "Param": "/usr/lib/jvm/jre/bin/java -Djavax.sql.DataSource.Factory=org.apache.commons.dbcp.BasicDataSourceFactory -classpath /usr/share/tomcat/bin/bootstrap.jar:/usr/share/tomcat/bin/tomcat-juli.jar:/usr/share/java/commons-daemon.jar -Dcatalina.base=/usr/share/tomcat -Dcatalina.home=/usr/share/tomcat -Djava.endorsed.dirs= -Djava.io.tmpdir=/var/cache/tomcat/temp -Djava.util.logging.config.file=/usr/share/tomcat/conf/logging.properties -Djava.util.logging.manager=org.apache.juli.ClassLoaderLogManager org.apache.catalina.startup.Bootstrap start",
                "ParentProcessName": "systemd",
                "Pid": "6721",
                "Port": "8080",
                "Ppid": "1",
                "ProcessName": "org.apache.catalina.startup.Bootstrap",
                "ProcessPath": "/usr/lib/jvm/java-1.8.0-openjdk-1.8.0.412.b08-1.el7_9.x86_64/jre/bin/java",
                "ProcessVersion": "7.0.76",
                "Proto": "tcp",
                "StartTime": 1780466988,
                "Teletype": "?",
                "UpdateTime": 1780902825,
                "User": "tomcat"
            }
        ],
        "Total": 7,
        "RequestId": "ebcc4764-1146-4d1e-9e80-cbd387f9c598"
    }
}
```

