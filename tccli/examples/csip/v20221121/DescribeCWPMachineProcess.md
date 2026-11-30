**Example 1: 1**



Input: 

```
tccli csip DescribeCWPMachineProcess --cli-unfold-argument  \
    --MemberId mem-a01 \
    --Filter.Limit 1 \
    --InstanceId ins-4ty8h8gy
```

Output: 
```
{
    "Response": {
        "Processes": [
            {
                "Desc": "",
                "FirstTime": 1780470098,
                "GroupName": "tomcat",
                "HasSign": 0,
                "InstallByPackage": 0,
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
                "Name": "org.apache.catalina.startup.Bootstrap",
                "PackageName": "",
                "Param": "/usr/lib/jvm/jre/bin/java -Djavax.sql.DataSource.Factory=org.apache.commons.dbcp.BasicDataSourceFactory -classpath /usr/share/tomcat/bin/bootstrap.jar:/usr/share/tomcat/bin/tomcat-juli.jar:/usr/share/java/commons-daemon.jar -Dcatalina.base=/usr/share/tomcat -Dcatalina.home=/usr/share/tomcat -Djava.endorsed.dirs= -Djava.io.tmpdir=/var/cache/tomcat/temp -Djava.util.logging.config.file=/usr/share/tomcat/conf/logging.properties -Djava.util.logging.manager=org.apache.juli.ClassLoaderLogManager org.apache.catalina.startup.Bootstrap start",
                "ParentProcessName": "systemd",
                "Path": "/usr/lib/jvm/java-1.8.0-openjdk-1.8.0.412.b08-1.el7_9.x86_64/jre/bin/java",
                "Pid": "6721",
                "Ppid": "1",
                "StartTime": 1780466988,
                "Tty": "?",
                "Type": "S",
                "UpdateTime": 1780902825,
                "User": "tomcat",
                "Version": "7.0.76"
            }
        ],
        "Total": 29,
        "RequestId": "ca19ba8c-a8c1-460c-bbe8-ba2246de7ec0"
    }
}
```

