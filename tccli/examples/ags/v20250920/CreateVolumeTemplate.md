**Example 1: 创建模板示例**



Input: 

```
tccli ags CreateVolumeTemplate --cli-unfold-argument  \
    --VolumeTemplateName testa \
    --AccessMode ReadWriteOnce \
    --ReclaimPolicy Retain \
    --StorageSpec.Cfs.FileSystemId cfs-n2dttaz7 \
    --StorageSpec.Cfs.PathPattern workspaces/${reuse_key} \
    --StorageType Cfs \
    --VolumeNamePattern agent-workspace-${reuse_key} \
    --DefaultCapacity 100Gi \
    --StorageRoleArn qcs::cam::uin/10001:roleName/AGSCFSRole
```

Output: 
```
{
    "Response": {
        "RequestId": "490ef74c-674d-491f-bbbf-fd8a94229078"
    }
}
```

