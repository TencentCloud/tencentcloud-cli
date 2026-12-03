**Example 1: 下载活跃设备数量统计**

下载活跃设备数量统计

Input: 

```
tccli mna DownloadActiveDeviceCount --cli-unfold-argument ```

Output: 
```
{
    "Response": {
        "FilePath": "http***/mpacc-***8*****9.cos.ap-s*a****i.myqcloud.c**/statis***s/*n****01********0_0__0.*lsx***********r*ty-**ken=jU68pl**F****2H1S*5dW**M***4**M*f02*****536a*f52********1f79d6e******uCR7P****_BKjW*7Is*65PACR*********O*Z**vB7Oc****SVExV*Nk***p******yZ**dksTI9r5yXd**rSTm**_**K4dgR*****tFqNRHL****iSXX1*6uDAk*Ih*****J3Y7VspAMu**********im-zg7Hrrm9vD8zmE*********************1sSRMF************************jkmTGl************R********_CidmiVf0I**************aA&q-sign-alg***t************=A*******I7l*************I0******uxrCCH*****Q**G2ko****************AV&q-s****time=1789025741%3B17890****1&****y*******789025741**B1789*****1********r-list=hos*****************t*******s************n&q-s***a**************278****************************",
        "RequestId": "5f5ada8a-c001-4f4c-a106-2e1b446a482f"
    }
}
```

**Example 2: 按应用下载活跃设备数量统计**

下载指定应用活跃设备数量统计

Input: 

```
tccli mna DownloadActiveDeviceCount --cli-unfold-argument  \
    --ApplicationId app-zdsbik***e
```

Output: 
```
{
    "Response": {
        "FilePath": "https:/*mpacc-1258344699.cos.ap**ha*g**i**y***o*d**om/statis****/*na_*****659*****_0_ap***d***k*xye***xls*?*****-sec*ri********=j****l*g******H1*6*d*j5*9****YMa2c******c****a7f***6*2****c**2****t*h*C***prn******s7P**************P*MV*E*L*v***kq*DLI**J*****W**A*IYr*3***v******6l******y**X*7CYZO**f**********C*Go_***GhqFDqR***P***z**-******L**j*J*cGqj*********0*4****tfw****eq**jF9FC******O******g***jO*****BA**E*MR**v*Dl*0*b****P***f****p6*_***R****p**cy*Fp****X*q*4I0*************g****h*=****&q-a**********9************Y-A-KD**5**DE*59**0*-hX****gb4-VG*****G*S****m*&*-**g*-**m**1789*******3B*******368*q*k*y-time=17890257**************8&q-he********t*h**t&****l-param-lis****c**-se**ri*********q-sign**ure=**********e8c10588415ab**20b1**776******",
        "RequestId": "d798fe11-7809-4319-a686-79887f932424"
    }
}
```

