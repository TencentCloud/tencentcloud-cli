**Example 1: 自定义页面展示**



Input: 

```
tccli waf DescribeCustomPage --cli-unfold-argument  \
    --Offset 8 \
    --Limit 2
```

Output: 
```
{
    "Response": {
        "Pages": [
            {
                "ContentType": "text/html",
                "CreateTime": "2025-09-21T16:43:32+08:00",
                "CustomHeaders": [
                    {
                        "Key": "uuid",
                        "Type": "default",
                        "Value": ""
                    }
                ],
                "Description": "",
                "Html": "测试响应页面",
                "ID": "8388646",
                "Mode": 0,
                "Name": "test-demo-07",
                "PageRuleCount": 0,
                "Source": "custom",
                "Status": 504,
                "Type": "response"
            },
            {
                "ContentType": "text/html",
                "CreateTime": "2025-09-21T16:39:33+08:00",
                "CustomHeaders": [
                    {
                        "Key": "uuid",
                        "Type": "default",
                        "Value": ""
                    }
                ],
                "Description": "",
                "Html": "响应页面测试",
                "ID": "8388644",
                "Mode": 1,
                "Name": "tets-demo-05",
                "PageRuleCount": 0,
                "Source": "custom",
                "Status": 502,
                "Type": "response"
            }
        ],
        "RequestId": "0d64fcea-f34e-421f-9ddf-5849ac996bc1",
        "TotalCount": 13
    }
}
```

