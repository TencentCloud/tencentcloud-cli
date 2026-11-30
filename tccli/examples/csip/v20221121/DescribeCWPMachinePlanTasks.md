**Example 1: 1**



Input: 

```
tccli csip DescribeCWPMachinePlanTasks --cli-unfold-argument  \
    --MemberId mem-a01 \
    --Filter.Limit 1 \
    --InstanceId ins-4ty8h8gy
```

Output: 
```
{
    "Response": {
        "PlanTasks": [
            {
                "Command": "flock -xn /tmp/stargate.lock -c '/usr/local/qcloud/stargate/admin/start.sh > /dev/null 2>&1 &'",
                "ConfigPath": "/var/spool/cron/root",
                "Cycle": "*/5 * * * * ",
                "FirstTime": 1779677921,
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
                "Status": "1",
                "UpdateTime": 1780902824,
                "User": "root"
            }
        ],
        "Total": 4,
        "RequestId": "002e0385-48b6-463f-a287-833f6dd502ee"
    }
}
```

