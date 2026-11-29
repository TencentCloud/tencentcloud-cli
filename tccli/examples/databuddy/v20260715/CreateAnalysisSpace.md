**Example 1: 创建分析空间**

创建分析空间

Input: 

```
tccli databuddy CreateAnalysisSpace --cli-unfold-argument  \
    --WorkspaceId 17678671667189298 \
    --Name 分析空间名称 \
    --Description 分析空间描述 \
    --Resources.0.ResourceType TABLE \
    --Resources.0.ResourceId test_milechen.test.test \
    --ExampleQuestions 'What data is available in this space and what analyses can be performed?' \
    --SpaceType 1
```

Output: 
```
{
    "Response": {
        "Data": {
            "AnalysisSpaceId": "868495281246203904"
        },
        "RequestId": "2f8e0a6d-0ae0-4142-855a-6c4b70fcff10"
    }
}
```

