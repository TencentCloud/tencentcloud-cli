**Example 1: ImagePreprocess示例**



Input: 

```
tccli ocr QuestionAnswerAgent --cli-unfold-argument  \
    --ImageUrl https://ocr-demo-1254418846.cos.ap*********************************SubmitQuestionMarkAgentJob/1.jpeg \
    --EnableCropEnhance True
```

Output: 
```
{
    "EventType": "ImagePreprocess",
    "EventIndex": 1,
    "RequestId": "5786c75d-3b15-4afb-a80f-8b7103d22775",
    "Timestamp": 1796283137005,
    "Method": "CropEnhance",
    "Width": 1076,
    "Height": 1973,
    "OrgWidth": 1080,
    "OrgHeight": 1920,
    "Angle": 0,
    "DurationMs": 852,
    "Succeeded": true
}
```

**Example 2: Progress示例**



Input: 

```
tccli ocr QuestionAnswerAgent --cli-unfold-argument  \
    --ImageUrl https://ocr-demo1254418846.cos.ap*********************************SubmitQuestionMarkAgentJob/1.jpeg \
    --EnableCropEnhance True
```

Output: 
```
{
    "EventType": "Progress",
    "EventIndex": 2,
    "RequestId": "5786c75d-3b15-4afb-a80f-8b7103d22775",
    "Timestamp": 1796283137005,
    "Stage": "ImagePreprocess",
    "Status": "End",
    "DurationMs": 852,
    "ImageUrl": "https://aiart-1258344699.cos.ap-guangzhou.myqcloud.com/tmp_images/251138050/5786c75d-3b15-4afb-a80f-8b7103d22775-crop-p0-ba573898932af**************************************************************************************************************************************796284937&q-key-time=1796283137%3B1796284937&q-header-list=host&q-url-param-list=&q-signature=0bad51b03c2c4b289cb7d392af5a7148388fd728"
}
```

**Example 3: QuestionMarking示例**



Input: 

```
tccli ocr QuestionAnswerAgent --cli-unfold-argument  \
    --ImageUrl https://ocr-demo-1254418846.cos.ap*********************************SubmitQuestionMarkAgentJob/1.jpeg \
    --EnableCropEnhance True
```

Output: 
```
{
  "EventType": "QuestionMarking",
  "EventIndex": 4,
  "RequestId": "5786c75d-3b15-4afb-a80f-8b7103d22775",
  "Timestamp": 1796283142484,
  "QuestionInfo": {
    "Angle": 0,
    "Height": 1973,
    "Width": 1076,
    "OrgHeight": 1920,
    "OrgWidth": 1080,
    "ReturnImageUrl": "https://aiart-1258344699.cos.ap-guangzhou.myqcloud.com/tmp_images/251138050/5786c75d-3b15-4afb-a80f-8b7103d22775-crop-p0-ba573898932af**************************************************************************************************************************************796284937&q-key-time=1796283137%3B1796284937&q-header-list=host&q-url-param-list=&q-signature=0bad51b03c2c4b289cb7d392af5a7148388fd728",
    "ResultList": [
      {
        "Question": [
          {
            "Text": "",
            "GroupType": "解答题",
            "Index": 0,
            "Coord": {
              "LeftTop": {
                "X": 67,
                "Y": 142
              },
              "RightTop": {
                "X": 1074,
                "Y": 142
              },
              "RightBottom": {
                "X": 1074,
                "Y": 512
              },
              "LeftBottom": {
                "X": 67,
                "Y": 512
              }
            },
            "PageIndex": 1,
            "ResultList": null
          }
        ],
        "Option": [],
        "Figure": [],
        "Table": [],
        "Answer": [],
        "Parse": [],
        "RightAnswer": "",
        "Subject": "数学",
        "KnowledgePoints": [],
        "Coord": [
          {
            "LeftTop": {
              "X": 67,
              "Y": 142
            },
            "RightTop": {
              "X": 1074,
              "Y": 142
            },
            "RightBottom": {
              "X": 1074,
              "Y": 512
            },
            "LeftBottom": {
              "X": 67,
              "Y": 512
            }
          }
        ],
        "CoordPageIndex": [
          1
        ],
        "AnswerAnalysis": "",
        "Grade": "小学"
      }
}
```

