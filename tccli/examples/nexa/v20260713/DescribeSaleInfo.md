**Example 1: 可售卖地域列表**

<p>查询可售卖地域与各地域下的可用区、可用磁盘类型</p>

Input: 

```
tccli nexa DescribeSaleInfo --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "RegionList": [
            {
                "Region": "ap-guangzhou",
                "RegionName": "广州地域",
                "Enable": 1,
                "ZoneList": [
                    {
                        "Zone": "ap-guangzhou-6",
                        "ZoneName": "广州六区",
                        "Enable": 1,
                        "DiskTypes": [
                            "CLOUD_PREMIUM",
                            "CLOUD_SSD",
                            "CLOUD_HSSD"
                        ]
                    },
                    {
                        "Zone": "ap-guangzhou-7",
                        "ZoneName": "广州七区",
                        "Enable": 1,
                        "DiskTypes": [
                            "CLOUD_PREMIUM",
                            "CLOUD_SSD",
                            "CLOUD_HSSD"
                        ]
                    }
                ]
            }
        ],
        "RequestId": "f9c48dd3-1fd6-4f31-99dd-137adac2fe82"
    }
}
```

