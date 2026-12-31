**Example 1: CreateLogUsageDetailExport 集成用例**



Input: 

```
tccli tokenhub CreateLogUsageDetailExport --cli-unfold-argument  \
    --From 2026-10-01T00:00:00+08:00 \
    --To 2026-10-02T00:00:00+08:00 \
    --ServiceType tokenhub \
    --Sort desc
```

Output: 
```
{
    "Response": {
        "EffectiveFrom": "",
        "EstimatedRows": 12500000,
        "ExportId": "lexp-mock-dmm8s4i9mfug",
        "RetentionDays": 30,
        "ShardCount": 4,
        "Status": "pending",
        "Truncated": false,
        "RequestId": "0b4da9ba-a6f0-4636-9b4b-5061e07ddc0b"
    }
}
```

