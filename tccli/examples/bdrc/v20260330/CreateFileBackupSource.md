**Example 1: 把腾讯云CFS注册为备份数据源**



Input: 

```
tccli bdrc CreateFileBackupSource --cli-unfold-argument  \
    --ResourceType CFS_AGENT \
    --ResourceId cfs-nm3i5d2t \
    --BackupSourceName brc_delif_src
```

Output: 
```
{
    "Response": {
        "BackupSourceId": "bs-elkrz9jg",
        "RequestId": "ebd35f72-09df-4721-aceb-896c4708b1d7"
    }
}
```

