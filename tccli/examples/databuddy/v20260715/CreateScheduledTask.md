**Example 1: 创建定时任务**

创建定时任务

Input: 

```
tccli databuddy CreateScheduledTask --cli-unfold-argument  \
    --WorkspaceId 17678671667189298 \
    --Name 你好 \
    --Prompt 你好 \
    --Schedule 0 0 9 * * * \
    --SessionType 1 \
    --ScheduleType 1 \
    --AnalysisSpaceId 870276404603285504 \
    --SkillIds anomaly-insight \
    --ModelId custom-local:glm-5.1 \
    --StartTime 0 \
    --EndTime 0
```

Output: 
```
{
    "Response": {
        "Data": {
            "Task": {
                "AnalysisSpaceId": "870276404603285504",
                "CreateTime": "1785400105263",
                "CreateUserUin": "700002164618",
                "EndTime": "0",
                "ModelId": "custom-local:glm-5.1",
                "ModifyTime": "1785400105541",
                "Name": "你好",
                "Prompt": "你好",
                "Schedule": "0 0 9 * * *",
                "ScheduleType": 1,
                "ScheduledTaskId": "87582",
                "SessionType": 1,
                "SkillIds": "anomaly-insight",
                "StartTime": "0",
                "Status": 1,
                "UpdateUserUin": "700002164618",
                "WorkspaceId": "17678671667189298"
            }
        },
        "RequestId": "6c004406-e27a-4e1d-a6ea-19fbc3b6bc20"
    }
}
```

