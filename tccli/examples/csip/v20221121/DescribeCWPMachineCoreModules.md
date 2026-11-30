**Example 1: 1**



Input: 

```
tccli csip DescribeCWPMachineCoreModules --cli-unfold-argument  \
    --MemberId mem-a01 \
    --Filter.Limit 1 \
    --InstanceId ins-4ty8h8gy
```

Output: 
```
{
    "Response": {
        "CoreModules": [
            {
                "Desc": "iSCSI Transport Interface",
                "FirstTime": 1779677921,
                "Id": "4746438",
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
                "ModuleCount": 0,
                "Name": "scsi_transport_iscsi",
                "Path": "/lib/modules/3.10.0-1160.119.1.el7.x86_64/kernel/drivers/scsi/scsi_transport_iscsi.ko.xz",
                "ProcessCount": 0,
                "Size": 108101,
                "UpdateTime": 1780902825,
                "Version": "2.0-870"
            }
        ],
        "Total": 57,
        "RequestId": "55c2ed3a-f5b0-4921-88af-145aa1962ba1"
    }
}
```

