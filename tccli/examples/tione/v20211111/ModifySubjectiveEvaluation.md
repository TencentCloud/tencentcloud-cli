**Example 1: 编辑主观评测**



Input: 

```
tccli tione ModifySubjectiveEvaluation --cli-unfold-argument  \
    --Name to-stop-2 \
    --InputDatasets.0.Id cfs-3vrxmpwb \
    --InputDatasets.0.Path /data/ceval \
    --Output.Type COS \
    --Output.Id 1250000001 \
    --Output.Path eval-output/glm-5.1 \
    --Models.0.PublicAlgo.GroupName Llama3 系列模型 \
    --Models.0.PublicAlgo.PublicAlgoVersionId llama3_8b-v1 \
    --Models.0.PublicAlgo.Version v1 \
    --Models.0.PublicAlgo.PublicAlgoGroupId llama3_8b \
    --ChargeType PREPAID \
    --ResourceGroupId rsg-xhxq64tl \
    --Resources.Cpu 8000 \
    --Resources.Memory 49152 \
    --Resources.Gpu 100 \
    --Resources.GpuType HCC-A100 \
    --ResourceGroupName eval \
    --TaskId eval-s123
```

Output: 
```
{
    "Response": {
        "RequestId": "requestid"
    }
}
```

