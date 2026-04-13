import requests, time

# 鸣潮签到 (roleId, userId 来自表单)
def mingchaoSignin(token, roleId, userId):
    urlsignin = "https://api.kurobbs.com/encourage/signIn/v2"
    headers = {
        "token": token,
        "devCode": "Kuro/2.2.0 KuroGameBox/2.2.0",
        "User-Agent": "Kuro/2.2.0 KuroGameBox/2.2.0",
        "source": "android"
    }
    datasign = {
        "gameId": "3",
        "serverId": "76402e5b20be2c39f095a152090afddc",
        "roleId": roleId,
        "userId": userId,
        "reqMonth": time.strftime("%m")
    }
    try:
        response = requests.post(urlsignin, headers=headers, data=datasign, timeout=30)
        # 检查响应状态码
        if response.status_code != 200:
            return (f"请求失败，状态码：{response.status_code}, 消息：{response.text}")
        response_data = response.json()
        if response_data.get("code") != 200:
            # 如果已经签到过，返回提示信息
            if "已签到" in str(response_data.get("msg", "")):
                return "今日已签到"
            return (f"请求失败，响应代码：{response_data.get('code')}, 消息：{response_data.get('msg')}")
        try:
            goods_names = getmingchaoSignprize(token, roleId, userId)
            return goods_names
        except ValueError as e:
            print(f"获取奖品失败：{e}")
            return "签到成功但未获取到奖品信息"
    except requests.exceptions.RequestException as e:
        return f"网络请求异常：{str(e)}"
    except Exception as e:
        return f"未知错误：{str(e)}"

# 鸣潮物品 (roleId, userId 来自表单)
def getmingchaoSignprize(token, roleId, userId):
    urlqueryRecord = "https://api.kurobbs.com/encourage/signIn/queryRecordV2"
    headers = {
        "token": token,
        "devCode": "Kuro/2.2.0 KuroGameBox/2.2.0",
        "User-Agent": "Kuro/2.2.0 KuroGameBox/2.2.0",
        "source": "android"
    }
    data = {
        "gameId": "3",
        "serverId": "76402e5b20be2c39f095a152090afddc",
        "roleId": roleId,
        "userId": userId
    }
    try:
        response = requests.post(urlqueryRecord, headers=headers, data=data, timeout=30)
        # 检查响应状态码
        if response.status_code != 200:
            return (f"请求失败，状态码：{response.status_code}, 消息：{response.text}")
        response_data = response.json()
        if response_data.get("code") != 200:
            return (f"请求失败，响应代码：{response_data.get('code')}, 消息：{response_data.get('msg')}")
        data = response_data["data"]
        if isinstance(data, list) and len(data) > 0:
            first_goods_name = data[0]["goodsName"]
            return first_goods_name
        return ("数据错误")
    except requests.exceptions.RequestException as e:
        return f"网络请求异常：{str(e)}"
    except Exception as e:
        return f"未知错误：{str(e)}"
