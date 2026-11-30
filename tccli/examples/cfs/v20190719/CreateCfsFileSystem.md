**Example 1: 创建文件系统实例**

创建文件系统场景

Input: 

```
tccli cfs CreateCfsFileSystem --cli-unfold-argument  \
    --Zone ap-guangzhou-2 \
    --NetInterface vpc \
    --PGroupId pgroupbasic
```

Output: 
```
{
    "Response": {
        "CreationTime": "",
        "CreationToken": "",
        "Encrypted": false,
        "FileSystemId": "",
        "FsName": "",
        "LifeCycleState": "",
        "SizeByte": 0,
        "ZoneId": 10002,
        "RequestId": "ebefc528-894a-4bc7-85a3-b060cb61c208"
    }
}
```

