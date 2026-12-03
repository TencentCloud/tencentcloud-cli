**Example 1: 获取评测后单条评测数据集内容**



Input: 

```
tccli tione DescribeJudgedDatum --cli-unfold-argument  \
    --TaskId eval-o1 \
    --DatasetIndex 1
```

Output: 
```
{
    "Response": {
        "Type": "USER",
        "Data": "see the protobuf def",
        "RequestId": "foo"
    }
}
```

