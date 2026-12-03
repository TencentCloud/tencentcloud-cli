**Example 1: 修改性能评测**



Input: 

```
tccli tione ModifyPerformanceEvaluation --cli-unfold-argument  \
    --TiProjectId 0 \
    --ModificationField.TaskId eval-pc11eu94txdog \
    --ModificationField.Name test-xt
```

Output: 
```
{
    "Response": {
        "TaskId": "eval-pc11eu94txdog",
        "RequestId": "8c75f3db-abf5-4bb9-a62b-cad844a729ed"
    }
}
```

