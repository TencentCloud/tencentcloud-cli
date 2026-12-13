**Example 1: 重跑工作流**

重跑工作流

Input: 

```
tccli databuddy RerunWorkflowRun --cli-unfold-argument  \
    --WorkspaceId 17623497097012366 \
    --WorkflowId af39770f-8090-435c-8121-b65bb20abf21 \
    --WorkflowRunId af39770f-8090-435c-8121-b65bb20abf21_1797001332997_p079368bfe24609ca \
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
                    "RunActionId": "cmd_20261211230258_000001",
                    "WorkflowId": "af39770f-8090-435c-8121-b65bb20abf21",
                    "WorkflowName": "gallop_workflow_1019",
                    "WorkflowRunId": "af39770f-8090-435c-8121-b65bb20abf21_1797001332997_p079368bfe24609ca"
                }
            ]
        },
        "RequestId": "caa8d4f3-af23-481f-a9bd-bc1a62b1779c"
    }
}
```

