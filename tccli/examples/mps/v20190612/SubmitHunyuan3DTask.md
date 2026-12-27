**Example 1: 仅生成几何（Geometry）**



Input: 

```
tccli mps SubmitHunyuan3DTask --cli-unfold-argument  \
    --ModelVersion 3.6 \
    --ImageUrl https://hunyuan-base-test-1258344703.cos.ap-guangzhou.myqcloud.com/public/test/eba3542f-5e19-4862-b95d-c2d28e7ef91e-latent.png \
    --GenerateType Geometry \
    --FaceCount 2000000 \
    --FaceStrictMode True
```

Output: 
```
{
    "Response": {
        "TaskId": "251006278-Aigc3D-5531e1ec2e06aafda997b5479ff5f3d0",
        "RequestId": "1a15321e-f92f-404e-8ccc-8b33d5359f14"
    }
}
```

**Example 2: 基于已有网格生成纹理（MeshUrl 自动强制 Texture）**



Input: 

```
tccli mps SubmitHunyuan3DTask --cli-unfold-argument  \
    --ModelVersion 3.6 \
    --ImageUrl https://hunyuan-base-test-1258344703.cos.ap-guangzhou.myqcloud.com/public/test/eba3542f-5e19-4862-b95d-c2d28e7ef91e-latent.png \
    --MeshUrl https://hunyuan-base-test-1258344703.cos.ap-guangzhou.myqcloud.com/public/test/5a6554c25b5ef0eec4c5e9de7107cdf3.obj \
    --KeepUV True \
    --EnablePBR True \
    --AddRma True \
    --TexRes 4k
```

Output: 
```
{
    "Response": {
        "TaskId": "251006278-Aigc3D-5531e1ec2e06aafda997b5479ff5f3d0",
        "RequestId": "1a15321e-f92f-404e-8ccc-8b33d5359f14"
    }
}
```

**Example 3: 多视角图生 3D**



Input: 

```
tccli mps SubmitHunyuan3DTask --cli-unfold-argument  \
    --ModelVersion 3.6 \
    --MultiViewImages.0.ViewType front \
    --MultiViewImages.0.ViewImageUrl https://hunyuan-base-test-1258344703.cos.ap-guangzhou.myqcloud.com/public/test/eba3542f-5e19-4862-b95d-c2d28e7ef91e-latent.png \
    --MultiViewImages.1.ViewType back \
    --MultiViewImages.1.ViewImageUrl https://hunyuan-base-test-1258344703.cos.ap-guangzhou.myqcloud.com/public/test/eba3542f-5e19-4862-b95d-c2d28e7ef91e-latent.png \
    --EnablePBR True
```

Output: 
```
{
    "Response": {
        "TaskId": "251006278-Aigc3D-5531e1ec2e06aafda997b5479ff5f3d0",
        "RequestId": "1a15321e-f92f-404e-8ccc-8b33d5359f14"
    }
}
```

**Example 4: 文生3D（v3.6-flash）**



Input: 

```
tccli mps SubmitHunyuan3DTask --cli-unfold-argument  \
    --ModelVersion 3.6-flash \
    --Prompt a cute chicken, cartoon style \
    --EnablePBR True \
    --TexRes 2k
```

Output: 
```
{
    "Response": {
        "TaskId": "251006278-Aigc3D-5531e1ec2e06aafda997b5479ff5f3d0",
        "RequestId": "1a15321e-f92f-404e-8ccc-8b33d5359f14"
    }
}
```

**Example 5: 转存到客户的COS**



Input: 

```
tccli mps SubmitHunyuan3DTask --cli-unfold-argument  \
    --ModelVersion 3.6 \
    --Prompt cute woman, high detail, 3d asset \
    --ResultFormat FBX \
    --StoreCosParam.CosBucketName test-251006278 \
    --StoreCosParam.CosBucketRegion ap-guangzhou \
    --StoreCosParam.CosBucketPath /
```

Output: 
```
{
    "Response": {
        "TaskId": "251006278-Aigc3D-5531e1ec2e06aafda997b5479ff5f3d0",
        "RequestId": "29a04b4f-7662-4cde-8111-adb6d3e729e6"
    }
}
```

