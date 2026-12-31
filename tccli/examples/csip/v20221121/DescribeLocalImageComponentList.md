**Example 1: 查询本地镜像组件列表**



Input: 

```
tccli csip DescribeLocalImageComponentList --cli-unfold-argument  \
    --Filter.Limit 20 \
    --Filter.Offset 0 \
    --Id 3346 \
    --MemberId mem-tencent-6f5795752f66e429
```

Output: 
```
{
    "Response": {
        "ComponentList": [
            {
                "ComponentId": 181,
                "Id": "5358",
                "ImageID": "3346",
                "Name": "setuptools",
                "Path": "usr/lib/python3.6/site-packages/setuptools-39.2.0.dist-info",
                "Type": "APP_COMPONENT",
                "Version": "39.2.0",
                "VulCount": 1
            }
        ],
        "TotalCount": 183,
        "RequestId": "80c209e0-f8b2-4bf8-b64c-b427561cb034"
    }
}
```

