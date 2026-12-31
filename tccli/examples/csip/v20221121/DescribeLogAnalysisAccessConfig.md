**Example 1: DescribeLogAnalysisAccessConfig-test2**



Input: 

```
tccli csip DescribeLogAnalysisAccessConfig --cli-unfold-argument  \
    --MemberId mem-********************e429
```

Output: 
```
{
    "Response": {
        "ActiveVersion": 1,
        "ConfigLogAccessList": [
            {
                "LogExpireTime": ""
            }
        ],
        "RequestId": "58301566-748d-4c9d-b525-04b60e472e3f"
    }
}
```

**Example 2: 参考数据存储配置列表**



Input: 

```
tccli csip DescribeLogAnalysisAccessConfig --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "ActiveVersion": 1,
        "ConfigLogAccessList": [
            {}
        ],
        "RequestId": "de016bd5-420b-425f-9e8e-1e16be084863"
    }
}
```

