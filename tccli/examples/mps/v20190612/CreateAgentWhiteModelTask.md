**Example 1: 示例**



Input: 

```
tccli mps CreateAgentWhiteModelTask --cli-unfold-argument  \
    --Model PRO \
    --Content.0.Type text \
    --Content.0.Text 一个人走路 \
    --PreviousTaskId **********-WmVideoTest-674cd6b0879c48892ef32a78a6a3****
```

Output: 
```
{
    "Response": {
        "TaskId": "**********-WmVideoTest-674cd6b0879c48892ef32a78a6a3****",
        "RequestId": "351f4642-1959-49c6-b6d7-24c7b37e2d3a"
    }
}
```

