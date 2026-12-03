**Example 1: CreateEvaluationSet**



Input: 

```
tccli tione CreateEvaluationSet --cli-unfold-argument  \
    --EvaluationSet.Mode ********************** \
    --EvaluationSet.Name ******** \
    --EvaluationSet.Dataset.Id  \
    --EvaluationSet.Dataset.Path / \
    --EvaluationSet.Dataset.Type COS \
    --EvaluationSet.Dataset.Name ******** \
    --EvaluationSet.Dataset.InferParam ******************************************************************************************************************** \
    --EvaluationSet.Dataset.CosPathInfo.Bucket jiajunyu-1317564324 \
    --EvaluationSet.Dataset.CosPathInfo.Region ap-shanghai \
    --EvaluationSet.Dataset.CosPathInfo.Paths judge-only/level1/level2/ \
    --EvaluationSet.AdministratorList.0.SubUin ************ \
    --EvaluationSet.AdministratorList.0.SubUinName  \
    --EvaluationSet.Description ******************** \
    --EvaluationSet.KeywordList ** \
    --EvaluationSet.Source USER \
    --EvaluationSet.Category EFFICIENCY
```

Output: 
```
{
    "Response": {
        "EvaluationSetId": "eval-**************",
        "RequestId": "requestid"
    }
}
```

