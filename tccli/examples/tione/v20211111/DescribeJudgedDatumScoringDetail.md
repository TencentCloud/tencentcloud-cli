**Example 1: 获取单条评测结果详情**



Input: 

```
tccli tione DescribeJudgedDatumScoringDetail --cli-unfold-argument  \
    --TaskId eval-o1 \
    --ModelNames model-1 \
    --DatasetIndex 1 \
    --DatumIndex 1 \
    --MetricName 准确率
```

Output: 
```
{
    "Response": {
        "RequestId": "foo",
        "Details": []
    }
}
```

