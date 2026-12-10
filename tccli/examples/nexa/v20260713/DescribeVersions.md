**Example 1: 示例1 查询可用版本列表**

<p>返回已开放使用的内核版本，Version 可直接作为 CreateInstances 的 KernelVersion</p>

Input: 

```
tccli nexa DescribeVersions --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "TotalCount": 1,
        "Items": [
            {
                "Version": "1.2507.1.0",
                "Tag": "stable",
                "ReleaseTime": "2026-12-03 09:20:49"
            }
        ],
        "RequestId": "utg53c01-000d-napt-jy0n-6hj4p0hw1vvo"
    }
}
```

