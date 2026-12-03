**Example 1: CreateBaseline**



Input: 

```
tccli tione CreateBaseline --cli-unfold-argument  \
    --Baseline.BaselineId eval-mb***3akgqhdvk \
    --Baseline.Source SUPPLIER \
    --Baseline.Name foo***baz \
    --Baseline.Category QUALITY \
    --Baseline.Creator.SubUin 1000***37428 \
    --Baseline.Creator.SubUinName ********** \
    --Baseline.Description  \
    --Baseline.UpdateTime 2026-04-27T03:07:36Z \
    --Baseline.ModelName * \
    --Baseline.SupplierName OpenAI \
    --Baseline.TaskId  \
    --Baseline.CreateTime 2026-04-27T03:07:14Z
```

Output: 
```
{
    "Response": {
        "BaselineId": "eval-**************",
        "RequestId": "5acfc768-9d16-4934-bfd1-959ff74a7b6f"
    }
}
```

