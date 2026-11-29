**Example 1: 更新定时任务的 MCPIds**

只更新 MCPIds 字段，其它字段保持原值

Input: 

```
tccli databuddy UpdateScheduledTask --cli-unfold-argument  \
    --WorkspaceId 17678671667189298 \
    --ScheduledTaskId 90521
```

Output: 
```
{
    "Response": {
        "Data": {
            "Task": {
                "AnalysisSpaceId": "890318468616564736",
                "CreateTime": "1791875313993",
                "CreateUserUin": "700002164619",
                "EndTime": "0",
                "MCPIds": "3b9a448717916228157141a8461e5",
                "ModelId": "glm-5.1",
                "ModifyTime": "1791901984488",
                "Name": "e2e-skill-1013-150816-改",
                "Prompt": "分析今天的数据",
                "Schedule": "0 0 10 * * *",
                "ScheduleType": 1,
                "ScheduledTaskId": "90521",
                "SessionType": 1,
                "SkillIds": "0f2366df1790154119664a8e3e110",
                "StartTime": "0",
                "Status": 0,
                "UpdateUserUin": "700002164619",
                "WorkspaceId": "17678671667189298"
            }
        },
        "RequestId": "9c391c1a-ea19-42bd-b8d7-56fc25d0e67a"
    }
}
```

