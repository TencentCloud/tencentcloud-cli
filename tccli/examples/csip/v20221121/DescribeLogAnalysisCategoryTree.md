**Example 1: 查询日志类型**

查询日志类型

Input: 

```
tccli csip DescribeLogAnalysisCategoryTree --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "CategoryList": [
            {
                "LogCategory": "access_control",
                "LogCategoryName": "访问控制",
                "LogSubCategory": [
                    {
                        "Key": "dns_acl",
                        "Value": "DNS开关"
                    }
                ],
                "Product": "cfw",
                "ProductName": "云防火墙"
            }
        ],
        "RequestId": "eb41226f-533b-4279-a74a-955232f01c1a"
    }
}
```

