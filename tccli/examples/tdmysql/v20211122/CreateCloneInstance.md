**Example 1: 用法**



Input: 

```
tccli tdmysql CreateCloneInstance --cli-unfold-argument  \
    --Zone ap-chengdu-2 \
    --VpcId vpc-3czcf0gu \
    --SubnetId subnet-kwhiz4kv \
    --SpecCode 1c2g \
    --Disk 50 \
    --StorageNodeNum 1 \
    --InstanceId tdsql3-c8l56f1lu9 \
    --StorageNodeCpu 1 \
    --StorageNodeMem 2 \
    --InstanceName fakerluo-clone-prepaid-04 \
    --BackupName /tdsql3_ap_chengdu/260208705/tdsql3-c8l56f1lu9/automatic/physical/full-backup/2026-08-26/1787745606/tdstore-data \
    --CreateVersion 21.6.4.0 \
    --InstanceType hybrid \
    --StorageType CLOUD_HSSD \
    --Zones ap-chengdu-2 \
    --FullReplications 1 \
    --SecurityGroupIds sg-9gak6v41
```

Output: 
```
{
    "Response": {
        "FlowId": 79480,
        "InstanceId": "tdsql3-gwwnnj51ud",
        "RequestId": "f148c03d-ba4a-4073-9708-7cf452248152"
    }
}
```

