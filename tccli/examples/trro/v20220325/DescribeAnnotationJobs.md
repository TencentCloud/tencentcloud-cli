**Example 1: 调用示例1**



Input: 

```
tccli trro DescribeAnnotationJobs --cli-unfold-argument  \
    --Offset 0 \
    --Limit 10 \
    --Status 1 \
    --InputPath ai-annotation-test-input
```

Output: 
```
{
    "Response": {
        "Jobs": [
            {
                "AnnotationType": 3,
                "CreateTime": "1788184838",
                "FinishTime": "0",
                "IngestStatus": 1,
                "InputPath": "ai-annotation-test-input-1258344699/batch-test/1qLIfbvfNo_0099.mp4",
                "JobId": "3ufulistdemo01",
                "JobType": 1,
                "Status": 1,
                "TotalNumber": 2
            }
        ],
        "Limit": 10,
        "Offset": 0,
        "TotalCount": 4,
        "RequestId": "c814dcbd-4269-49d6-999f-da2eea7ee42f"
    }
}
```

**Example 2: 调用示例2**



Input: 

```
tccli trro DescribeAnnotationJobs --cli-unfold-argument  \
    --JobIds 3y4fdzlgm14a
```

Output: 
```
{
    "Response": {
        "Jobs": [
            {
                "AnnotationType": 3,
                "CreateTime": "1796203330",
                "FinishTime": "1796203950",
                "IngestStatus": 1,
                "InputPath": "htt**************************p****************************o****************************p*****************************326**hea*********.m****-*mz-*l*o*****=A***********A2****-*********s****o*****AB******Amz***********=A*I***********Bj6*****************Iu*2******202********a***************w*4_r************-Dat**********T092****&X*A****x****s******0****m*******************t***id=G*tO*j**********S****t**e*3***a*****c2e*******d*****9**4******3**85d**6******7ea*f*270ccc9",
                "JobId": "3y4fdzlgm14a",
                "JobType": 1,
                "Status": 3,
                "TaskStatusCount": "{\"6\":1}",
                "TotalNumber": 1
            }
        ],
        "Limit": 0,
        "Offset": 0,
        "TotalCount": 1,
        "RequestId": "11514f2f-c81b-4e58-8a87-5c8a171d6577"
    }
}
```

