**Example 1: 获取层版本详情**

获取层版本详情

Input: 

```
tccli scf GetLayerVersion --cli-unfold-argument  \
    --LayerName example-layer \
    --LayerVersion 1
```

Output: 
```
{
    "Response": {
        "Status": "Active",
        "LayerVersion": 1,
        "CodeSha256": "5227cebcf810479d237b335cbfa4562277c431ad780677adb9183fcddf995b8d",
        "Description": "desc",
        "LicenseInfo": "",
        "AddTime": "2019-11-26 16:15:33",
        "Location": "https://example.com/layers/example-layer/1/layer.zip",
        "CompatibleRuntimes": [
            "Nodejs18.15"
        ],
        "LayerName": "example-layer",
        "RequestId": "6c7578ed-b816-4e50-930a-54e855452b8b"
    }
}
```

