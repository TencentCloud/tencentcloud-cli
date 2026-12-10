**Example 1: 示例1 查询 Nexa 引擎售卖规格**

<p>查询 Nexa 引擎（默认引擎）的售卖规格档位</p>

Input: 

```
tccli nexa DescribeSpecs --cli-unfold-argument  \
    --Engine Nexa
```

Output: 
```
{
    "Response": {
        "SpecSet": [
            {
                "SpecCode": "1C2G",
                "SpecName": "标准版 1C2G",
                "Cpu": 1,
                "Memory": 2,
                "Disk": 100,
                "DiskMin": 20,
                "DiskMax": 1000,
                "NodeMin": 1,
                "NodeMax": 1,
                "DiskTypes": [
                    "CLOUD_PREMIUM",
                    "CLOUD_SSD",
                    "CLOUD_HSSD"
                ]
            },
            {
                "SpecCode": "2C4G",
                "SpecName": "标准版 2C4G",
                "Cpu": 2,
                "Memory": 4,
                "Disk": 100,
                "DiskMin": 20,
                "DiskMax": 1000,
                "NodeMin": 1,
                "NodeMax": 1,
                "DiskTypes": [
                    "CLOUD_PREMIUM",
                    "CLOUD_SSD",
                    "CLOUD_HSSD"
                ]
            }
        ],
        "RequestId": "utg53c01-000d-napt-orcc-6jr4r0jxywkk"
    }
}
```

**Example 2: 示例2 查询宽表引擎售卖规格**

<p>宽表规格带 StorageType/SpecType，同编码可能对应云盘与本地盘两档</p>

Input: 

```
tccli nexa DescribeSpecs --cli-unfold-argument  \
    --Engine WideTable
```

Output: 
```
{
    "Response": {
        "SpecSet": [
            {
                "SpecCode": "1C2G",
                "SpecName": "",
                "Cpu": 1,
                "Memory": 2,
                "Disk": 50,
                "DiskMin": 50,
                "DiskMax": 8000,
                "NodeMin": 3,
                "NodeMax": 99,
                "DiskTypes": [],
                "StorageType": "CLOUD_SSD",
                "SpecType": "1:2"
            },
            {
                "SpecCode": "1C2G",
                "SpecName": "",
                "Cpu": 1,
                "Memory": 2,
                "Disk": 50,
                "DiskMin": 50,
                "DiskMax": 100,
                "NodeMin": 3,
                "NodeMax": 99,
                "DiskTypes": [],
                "StorageType": "LOCAL_SSD",
                "SpecType": "1:2"
            }
        ],
        "RequestId": "utg53c01-000d-napr-si8c-6ja41049w9ri"
    }
}
```

