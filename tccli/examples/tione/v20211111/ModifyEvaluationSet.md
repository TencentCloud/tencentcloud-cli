**Example 1: ModifyEvaluationSet**



Input: 

```
tccli tione ModifyEvaluationSet --cli-unfold-argument  \
    --EvaluationSet.EvaluationSetId eval-************** \
    --EvaluationSet.Mode INFER_EVALUATE \
    --EvaluationSet.Name MMLU \
    --EvaluationSet.Dataset.Id mmlu \
    --EvaluationSet.Dataset.Path /data/mmlu \
    --EvaluationSet.Dataset.Type BUILT_IN_OBJDS \
    --EvaluationSet.Dataset.Name MMLU \
    --EvaluationSet.AdministratorList.0.SubUin *** \
    --EvaluationSet.AdministratorList.0.SubUinName ***** \
    --EvaluationSet.Description ***********
```

Output: 
```
{
    "Response": {
        "EvaluationSetId": "eval-**************",
        "RequestId": "db2f152e-a08d-489b-88be-0b9258dc7ada"
    }
}
```

