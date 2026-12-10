**Example 1: 示例1 创建单节点实例（最低规格）**

<p>最小可用请求：1C2G 单节点（DeployMode=SingleNode），20GB 云盘，指定主可用区 ap-guangzhou-7；调用后立即返回实例ID与创建流程ID，实例随后由流程置为 running</p>

Input: 

```
tccli nexa CreateInstances --cli-unfold-argument  \
    --InstanceName nexa-test-01 \
    --Zone ap-guangzhou-7 \
    --VpcId vpc-qiw9x3c7 \
    --SubnetId subnet-fqjveegs \
    --Cpu 1 \
    --Memory 2 \
    --DiskSize 20 \
    --DiskType CLOUD_SSD \
    --NodeCount 1 \
    --KernelVersion 1.2507.1.0 \
    --AdminPassword Nexa@2026Create \
    --DeployMode SingleNode
```

Output: 
```
{
    "Response": {
        "InstanceIds": [
            "tdsqlnexa-fyglwl6kti"
        ],
        "FlowId": "tdsqlnexa-fyglwl6kti-create-instance-1796626481842264814",
        "RequestId": "80e8c150-3351-44dc-b8a5-eca46648c2ba"
    }
}
```

**Example 2: 示例2 创建高可用实例并同时开通分析引擎（开启 TDE）**

<p>跨两个可用区的高可用实例，同时传入 Analysis 结构开通分析引擎并开启 TDE 加密；搜索、宽表、NTS、AI 引擎均未传，对应引擎不启用</p>

Input: 

```
tccli nexa CreateInstances --cli-unfold-argument  \
    --InstanceName nexa-ha-01 \
    --Zones ap-guangzhou-7 ap-guangzhou-6 \
    --VpcId vpc-qiw9x3c7 \
    --SubnetId subnet-fqjveegs \
    --Cpu 2 \
    --Memory 4 \
    --DiskSize 100 \
    --DiskType CLOUD_SSD \
    --NodeCount 3 \
    --KernelVersion 1.2507.1.0 \
    --AdminPassword Nexa@2026Create \
    --DeployMode HighAvailability \
    --Analysis.Enable True \
    --Analysis.Cpu 2 \
    --Analysis.Memory 4 \
    --Analysis.NodeCount 2 \
    --Analysis.DiskSize 200 \
    --Analysis.StorageType CLOUD_SSD \
    --Analysis.EnableEncryption True
```

Output: 
```
{
    "Response": {
        "InstanceIds": [
            "tdsqlnexa-k3mr8dzq1x"
        ],
        "FlowId": "tdsqlnexa-k3mr8dzq1x-create-instance-1796627848133770421",
        "RequestId": "5d2a7b41-9c6e-4f80-a1c3-3ee1f0a7b912"
    }
}
```

