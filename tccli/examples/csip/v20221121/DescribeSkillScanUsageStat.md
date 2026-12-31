**Example 1: 统计 Skill 扫描用量**



Input: 

```
tccli csip DescribeSkillScanUsageStat --cli-unfold-argument  \
    --StartTime 2026-08-01 00:00:00 \
    --EndTime 2026-08-26 23:59:59
```

Output: 
```
{
    "Response": {
        "DeductCount": 49,
        "PrepaidCount": 30,
        "PostpaidCount": 19,
        "RequestId": "a1b2c3d4-e5f6-7890-abcd-ef1234567890"
    }
}
```

