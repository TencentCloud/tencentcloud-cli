**Example 1: 运行工作流**



Input: 

```
tccli databuddy RunWorkflow --cli-unfold-argument  \
    --WorkspaceId 17623497097012366 \
    --WorkflowId af39770f-8090-435c-8121-b65bb20abf21 \
    --RunType 1
```

Output: 
```
{
    "Response": {
        "Data": {
            "ActionResults": [
                {
                    "ErrorMessage": "",
                    "OpStatus": true,
                    "RunActionId": "cmd_20261211224604_000001",
                    "WorkflowId": "af39770f-8090-435c-8121-b65bb20abf21",
                    "WorkflowName": "gallop_workflow_1019",
                    "WorkflowRunId": "af39770f-8090-435c-8121-b65bb20abf21_1797000364486_pe107dd7a66d28e02"
                }
            ]
        },
        "RequestId": "72492bb4-8ee6-4399-ba50-de0fbacd55d1"
    }
}
```

**Example 2: 高级运行工作流**



Input: 

```
tccli databuddy RunWorkflow --cli-unfold-argument  \
    --WorkspaceId 17623497097012366 \
    --WorkflowId af39770f-8090-435c-8121-b65bb20abf21 \
    --RunType 2 \
    --AdvancedParams.0.ParamKey ad_p1 \
    --AdvancedParams.0.ParamValue ad_p1_v
```

Output: 
```
{
    "Response": {
        "Data": {
            "ActionResults": [
                {
                    "ErrorMessage": "",
                    "OpStatus": true,
                    "RunActionId": "cmd_20261211225727_000001",
                    "WorkflowId": "af39770f-8090-435c-8121-b65bb20abf21",
                    "WorkflowName": "gallop_workflow_1019",
                    "WorkflowRunId": "af39770f-8090-435c-8121-b65bb20abf21_1797001047018_p4f132c84acfa2e9c"
                }
            ]
        },
        "RequestId": "b4190914-9d97-49fe-b16a-7ec0706cf967"
    }
}
```

