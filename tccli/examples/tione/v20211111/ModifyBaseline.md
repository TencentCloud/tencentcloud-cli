**Example 1: ModifyBaseline**



Input: 

```
tccli tione ModifyBaseline --cli-unfold-argument  \
    --Baseline.BaselineId eval-mb*******qhdvk \
    --Baseline.Source SUPPLIER \
    --Baseline.Name ff \
    --Baseline.Category QUALITY \
    --Baseline.Creator.SubUin ************ \
    --Baseline.Creator.SubUinName ********** \
    --Baseline.Description  \
    --Baseline.UpdateTime 2026-04-27T03:07:36Z \
    --Baseline.ModelName f \
    --Baseline.SupplierName OpenAI \
    --Baseline.TaskId  \
    --Baseline.CreateTime 2026-04-27T03:07:14Z
```

Output: 
```
{
    "Response": {
        "BaselineId": "eval-**************",
        "RequestId": "ab702a4c-80d5-47ca-bbe1-3069ec52bb8c"
    }
}
```

