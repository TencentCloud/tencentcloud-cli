**Example 1: 云应用按量计费，用量数据推送**



Input: 

```
tccli cloudapp SendMeasures --cli-unfold-argument  \
    --CloudappId cloudapp-pjhq5oyf \
    --ReportDate 2025-12-24T17:12:36+08:00 \
    --DosageList.0.DosageId mission-DawnMission-8d58bf14b68e4d3d9d05e703ff88852c-300 \
    --DosageList.0.Dosage 100 \
    --DosageList.0.StartTime 2025-12-24T17:11:45+08:00 \
    --DosageList.0.EndTime 2025-12-24T17:12:36+08:00
```

Output: 
```
{
    "Response": {
        "RequestId": "a62b0bf4-34de-4352-8cbc-fe3ecdb60a3b"
    }
}
```

