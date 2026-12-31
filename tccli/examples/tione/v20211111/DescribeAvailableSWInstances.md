**Example 1: 查询CVM实例与TI配置项信息示例**



Input: 

```
tccli tione DescribeAvailableSWInstances --cli-unfold-argument  \
    --ResourceGroupId rsg-12345678
```

Output: 
```
{
    "Response": {
        "Instances": [
            {
                "Id": "ins-oo0al2q6",
                "Name": "tins-kbm9wnmx",
                "Spec": {
                    "SpecId": "sv_tio_platform_cloud_pre_gpu_8c32g_1t4_sw",
                    "SpecName": "TI.SOFTWAREFEE.GN7.2XLARGE32.PRE",
                    "SpecAlias": "8核32GB T4*1",
                    "Available": true,
                    "AvailableRegion": [],
                    "SpecFeatures": [
                        "VpcENI",
                        "TurboCFS",
                        "COS",
                        "GooseFS",
                        "EMR",
                        "CBS",
                        "CFS"
                    ],
                    "SpecType": "GPU",
                    "GpuType": "T4",
                    "Pid": "1012310",
                    "CategoryId": "1024554"
                },
                "Price": 500
            },
            {
                "Id": "ins-rbf9onba",
                "Name": "eins-jxkgfp7f",
                "Spec": {
                    "SpecId": "sv_tio_platform_cloud_pre_gpu_28c116g_1a10_sw",
                    "SpecName": "TI.SOFTWAREFEE.PNV4.7XLARGE116.PRE",
                    "SpecAlias": "28核116GB A10*1",
                    "Available": true,
                    "AvailableRegion": [],
                    "SpecFeatures": [
                        "TurboCFS",
                        "COS",
                        "GooseFS",
                        "CBS",
                        "EMR",
                        "VpcENI",
                        "CFS"
                    ],
                    "SpecType": "GPU",
                    "GpuType": "A10",
                    "Pid": "1012310",
                    "CategoryId": "1024554"
                },
                "Price": 1140
            }
        ],
        "RequestId": "ABW-DescribeAvailableSWInstances"
    }
}
```

