**Example 1: ModifyEvaluationModelInfo**



Input: 

```
tccli tione ModifyEvaluationModelInfo --cli-unfold-argument  \
    --Supplier.Name OpenAI \
    --Supplier.URL http://www.abc.com \
    --Supplier.PathSuffix /v1/chat/completions \
    --Supplier.AuthorizationHTTPHeader.Key Authorization \
    --Supplier.AuthorizationHTTPHeader.Value Bearer XXX \
    --Supplier.AdministratorList.0.SubUin 100042146752 \
    --Supplier.AdministratorList.0.SubUinName lihua \
    --Supplier.ModelInfoList.0.Name my-model \
    --Supplier.ModelInfoList.0.Version v1 \
    --Supplier.ModelInfoList.0.GPUType H20 \
    --Supplier.ModelInfoList.0.Description 备注信息 \
    --Supplier.ModelInfoList.0.ModelInfoId eval-mod1a2b3c4d \
    --Supplier.ModelInfoList.0.SupplierId eval-sup1a2b3c4d \
    --Supplier.ModelInfoList.0.Creator.SubUin 100042146752 \
    --Supplier.ModelInfoList.0.Creator.SubUinName lihua \
    --Supplier.ModelInfoList.0.UpdateTime 2026-07-01T14:28:11+08:00 \
    --Supplier.ModelInfoList.0.CreateTime 2026-07-01T14:28:11+08:00 \
    --Supplier.SupplierId eval-sup1a2b3c4d \
    --Supplier.Creator.SubUin 100042146752 \
    --Supplier.Creator.SubUinName lihua \
    --Supplier.UpdateTime 2026-07-01T14:28:11+08:00 \
    --Supplier.CreateTime 2026-07-01T14:28:11+08:00 \
    --ModelInfo.Name my-model \
    --ModelInfo.Version v1 \
    --ModelInfo.GPUType H20 \
    --ModelInfo.Description 备注信息 \
    --ModelInfo.ModelInfoId eval-mod1a2b3c4d \
    --ModelInfo.SupplierId eval-sup1a2b3c4d \
    --ModelInfo.Creator.SubUin 100042146752 \
    --ModelInfo.Creator.SubUinName lihua \
    --ModelInfo.UpdateTime 2026-07-01T14:28:11+08:00 \
    --ModelInfo.CreateTime 2026-07-01T14:28:11+08:00
```

Output: 
```
{
    "Response": {
        "RequestId": "5acfc768-9d16-4934-bfd1-959ff74a7b6f"
    }
}
```

