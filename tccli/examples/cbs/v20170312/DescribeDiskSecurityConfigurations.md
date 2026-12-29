**Example 1: 查询云硬盘安全配置项**

查询云硬盘安全配置项

Input: 

```
tccli cbs DescribeDiskSecurityConfigurations --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "BindAutoSnapshotPolicy": [
            "ap-guangzhou-1",
            "ap-shanghai-1"
        ],
        "BackupDeleteDisk": [],
        "RequestId": "9c112e22-96c6-4300-831e-5d52c8d361fc"
    }
}
```

