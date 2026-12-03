**Example 1: CreateSubjectiveEvaluation**

创建主观评测接口

Input: 

```
tccli tione CreateSubjectiveEvaluation --cli-unfold-argument  \
    --Name judge-quality-20261130 \
    --Models.0.PublicAlgo.GroupName Llama2 系列模型 \
    --Models.0.PublicAlgo.PublicAlgoVersionId llama2_7b_chat-v1 \
    --Models.0.PublicAlgo.Version v1 \
    --Models.0.PublicAlgo.PublicAlgoGroupId llama2_7b_chat \
    --ChargeType PREPAID \
    --ResourceGroupId rsg-cdns4z5s \
    --Resources.Cpu 8000 \
    --Resources.Memory 49152 \
    --Resources.Gpu 100 \
    --Resources.GpuType HCC-A100 \
    --ResourceGroupName A100 \
    --InputDatasets.0.Id cfs-3vrxmpwb \
    --InputDatasets.0.Path /data/subjective \
    --Output.Id cfs-3vrxmpwb \
    --Output.Path /data/output
```

Output: 
```
{
    "Response": {
        "TaskId": "eval-sad3ts22mfs",
        "RequestId": "requestid"
    }
}
```

