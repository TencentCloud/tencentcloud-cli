**Example 1: 查询云硬盘安全配置项**

查询云硬盘安全配置项

Input: 

```
tccli cbs DescribeDiskSecurityConfigurations --cli-unfold-argument  \
    --ConfigurationTypes DEFAULT_ENCRYPTION
```

Output: 
```
{
    "Response": {
        "BindAutoSnapshotPolicy": [
            "ap-guangzhou-1",
            "ap-shanghai-1"
        ],
        "BackupDeleteDisk": [],
        "DefaultEncryption": {
            "State": "ENABLED",
            "KmsKeyId": "c5a0fa52-5ff1-4888-9fcb-612909a47db8"
        },
        "RequestId": "9c112e22-96c6-4300-831e-5d52c8d361fc"
    }
}
```

