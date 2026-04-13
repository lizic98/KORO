import requests, datetime, json, os
from key import token, devCode
from log import mc_log, logclean
from mcUtil import mingchaoRefresh, serverSwich
from mcSign import mingchaoSignin
from mcWrite import mcServerWrite, mcBaseWrite, mcIndexWrite

# 检查必要的凭证是否存在
if not token:
    print("错误：未找到 COOKIE 凭证，请在 GitHub Secrets 中配置 COOKIE")
    exit(1)

if not devCode:
    print("警告：未找到 devCode 凭证，尝试使用默认值")
    devCode = "Kuro/2.2.0 KuroGameBox/2.2.0"

try:
    class mingchaoTableCode:
        data = json.loads(str(mingchaoRefresh(token)))

        userId = data['data']['userId']
        roleId = data['data']['roleId']
        roleName = data['data']['roleName']
        serverName = data['data']['serverName']
        serverTime = datetime.datetime.fromtimestamp(data['data']['serverTime'])

        signInTxt = data['data']['signInTxt']

        energyData = data['data']['energyData']
        livenessData = data['data']['livenessData']
        battlePassData = data['data']['battlePassData']

    mc = mingchaoTableCode()

    # ==============================================================================

    serverSwich(token, devCode)

    mcServerWrite(mc.roleId,mc.roleName,mc.serverName,mc.serverTime,mc.signInTxt,mc.energyData,mc.livenessData,mc.battlePassData)
    # mcBaseWrite(token, mc.roleId, mc.userId)
    # 区域探索度
    # mcIndexWrite(token, mc.roleId, mc.userId)

    # 云端不做判断
    print('签到\n'+mingchaoSignin(token, mc.roleId, mc.userId))
    # if mc.signInTxt != '已完成签到':
    #     print('获得补给：'+mingchaoSignin(token, mc.roleId, mc.userId))

    # ==============================================================================

    logclean('mc_',mc_log)
except Exception as e:
    print(f"执行出错：{str(e)}")
    # 清理日志
    try:
        logclean('mc_',mc_log)
    except:
        pass
    exit(1)
