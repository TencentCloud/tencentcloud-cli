**Example 1: 导入单台设备**

导入单台设备，ChcHosts 仍需使用数组形式

Input: 

```
tccli cvm ImportChcHosts --cli-unfold-argument  \
    --ChcHosts.0.SerialNumber 2102************002Q \
    --ChcHosts.0.Cpu 20 \
    --ChcHosts.0.Memory 256 \
    --ChcHosts.0.Disk 600GB 12G SAS 10K 2.5in HDD*6 \
    --ChcHosts.0.NetworkCardBandwidth 10G \
    --ChcHosts.0.Architecture X86 \
    --ChcHosts.0.BootMode LEGACY \
    --ChcHosts.0.DeviceType M02 \
    --ChcHosts.0.BmcUser ZZidcAdmin \
    --ChcHosts.0.Password Te*****34
```

Output: 
```
{
    "Response": {
        "TaskId": "148",
        "RequestId": "0adccb44-b1e2-4179-aec2-47816616a709"
    }
}
```

**Example 2: 导入多台设备**

批量导入多台设备，单次最多 100 台

Input: 

```
tccli cvm ImportChcHosts --cli-unfold-argument  \
    --ChcHosts.0.SerialNumber 2102************002Q \
    --ChcHosts.0.Cpu 20 \
    --ChcHosts.0.Memory 256 \
    --ChcHosts.0.Disk 600GB 12G SAS 10K 2.5in HDD*6 \
    --ChcHosts.0.NetworkCardBandwidth 10G \
    --ChcHosts.0.Architecture X86 \
    --ChcHosts.0.BootMode LEGACY \
    --ChcHosts.0.DeviceType M02 \
    --ChcHosts.0.BmcUser ZZidcAdmin \
    --ChcHosts.0.Password Te*****34 \
    --ChcHosts.1.SerialNumber 2102************002R \
    --ChcHosts.1.Cpu 20 \
    --ChcHosts.1.Memory 256 \
    --ChcHosts.1.Disk 600GB 12G SAS 10K 2.5in HDD*6 \
    --ChcHosts.1.NetworkCardBandwidth 10G \
    --ChcHosts.1.Architecture X86 \
    --ChcHosts.1.BootMode LEGACY \
    --ChcHosts.1.DeviceType M02 \
    --ChcHosts.1.BmcUser ZZidcAdmin \
    --ChcHosts.1.Password Te*****34
```

Output: 
```
{
    "Response": {
        "TaskId": "150",
        "RequestId": "eaf5c7f2-6826-458f-bc74-1a44567e2994"
    }
}
```

