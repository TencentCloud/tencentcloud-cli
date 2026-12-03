**Example 1: DescribeScoringDetail**

获取打分详情

Input: 

```
tccli tione DescribeScoringDetail --cli-unfold-argument  \
    --TaskId eval-sad4i3gee72 \
    --Index 0
```

Output: 
```
{
    "Response": {
        "DatasetProgress": [
            {
                "DatasetCFSConfig": {
                    "Id": "cfs-mhme8hlj",
                    "Path": "/eval2/people-json/test_qa.jsonl"
                },
                "ScoredCount": 0,
                "TotalCount": 4
            },
            {
                "DatasetCFSConfig": {
                    "Id": "cfs-mhme8hlj",
                    "Path": "/eval2/people-csv/test1_qacsv.csv"
                },
                "ScoredCount": 0,
                "TotalCount": 4
            }
        ],
        "Filters": [],
        "Index": 1,
        "RequestId": "requestid",
        "ScoreInfo": {
            "Prompt": "752+361+181+933+235+986=",
            "ResponseScores": [
                {
                    "IsScored": false,
                    "Key": "model-2",
                    "Response": "3333",
                    "Score": 0
                },
                {
                    "IsScored": false,
                    "Key": "model-1",
                    "Response": "752+361+181+933+235+986=  3522.",
                    "Score": 0
                },
                {
                    "IsScored": false,
                    "Key": "model-2",
                    "Response": "3333",
                    "Score": 0
                }
            ],
            "StandardResponse": "3448"
        },
        "TaskId": "eval-sad4i3gee72",
        "Tip": "NO_PREV"
    }
}
```

