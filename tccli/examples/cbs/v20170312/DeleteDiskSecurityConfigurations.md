**Example 1: 删除云盘安全配置项**

删除默认绑定定期快照策略配置

Input: 

```
tccli cbs DeleteDiskSecurityConfigurations --cli-unfold-argument  \
    --BindAutoSnapshotPolicy true
```

Output: 
```
{
    "Response": {
        "RequestId": "8faedc8f-7941-4d24-b4ba-e23999asdsafsd"
    }
}
```

