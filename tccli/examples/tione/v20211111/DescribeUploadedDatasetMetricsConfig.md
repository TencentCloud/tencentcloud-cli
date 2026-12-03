**Example 1: 获取已上传文件解析后的指标配置**



Input: 

```
tccli tione DescribeUploadedDatasetMetricsConfig --cli-unfold-argument  \
    --DatasetNames foo
```

Output: 
```
{
    "Response": {
        "RequestId": "foo",
        "DatasetMetricsIds": [
            {
                "DatasetName": "foo",
                "DatasetMetricsId": "eval-d1"
            }
        ]
    }
}
```

