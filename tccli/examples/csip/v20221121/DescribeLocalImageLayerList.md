**Example 1: 查询本地镜像层信息列表**



Input: 

```
tccli csip DescribeLocalImageLayerList --cli-unfold-argument  \
    --Filter.Limit 2000 \
    --Filter.Offset 0 \
    --Id 3346 \
    --MemberId mem-tencent-6f5795752f66e429
```

Output: 
```
{
    "Response": {
        "LayerList": [
            {
                "LayerCmd": "/bin/sh -c #(nop)  CMD [\"/bin/bash\"]",
                "LayerCreateTime": "2021-09-16T02:20:05+08:00",
                "LayerId": "",
                "LayerIndex": 3,
                "Size": 0
            }
        ],
        "TotalCount": 3,
        "RequestId": "088480cb-7f88-4eef-b970-4a6e1f6a12a4"
    }
}
```

