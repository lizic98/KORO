# KORO - 鸣潮自动签到

使用 GitHub Actions 实现《鸣潮》(Wuthering Waves) 每日自动签到功能。

## 功能特点

- ✅ 每日自动签到
- ✅ 获取签到奖励信息
- ✅ 显示角色基本信息（等级、体力、活跃度等）
- ✅ 完善的错误处理和日志记录
- ✅ 支持多账户扩展

## 使用说明

### 1. 获取 Token 和 devCode

#### 方法一：通过浏览器开发者工具
1. 打开 [库洛游戏官网](https://www.kurobbs.com/) 并登录
2. 按 F12 打开开发者工具，切换到 Network（网络）标签
3. 刷新页面或进行任意操作
4. 找到任意 API 请求，查看请求头（Headers）
5. 复制 `token` 的值（格式类似：`eyJhbGciOiJIUzI1NiJ9...`）
6. 复制 `devCode` 的值（格式类似：`Kuro/2.2.0 KuroGameBox/2.2.0` 或纯数字设备码）

#### 方法二：通过手机 App
1. 下载并安装库洛游戏盒 App
2. 登录后进入抓包工具（需要 root 或使用代理工具如 HttpCanary）
3. 抓取 API 请求中的 token 和 devCode

### 2. 配置 GitHub Secrets

1. 进入你的仓库页面
2. 点击 **Settings**（设置）
3. 在左侧菜单选择 **Secrets and variables** → **Actions**
4. 点击 **New repository secret**（新建仓库密钥）
5. 添加以下两个密钥：

   | Name | Value |
   |------|-------|
   | `COOKIE` | 你的 token 值（如：`eyJhbGciOiJIUzI1NiJ9...`） |
   | `devCode` | 你的设备码（如：`Kuro/2.2.0 KuroGameBox/2.2.0`） |

### 3. 启用 GitHub Actions

1. 进入仓库的 **Actions** 标签页
2. 找到 "鸣潮签到" workflow
3. 点击 **Enable workflow**（如果尚未启用）
4. 可以手动触发一次测试：点击 **Run workflow** → **Run workflow**

### 4. 查看运行结果

- Actions 运行完成后，查看输出日志
- 签到成功会显示获得的奖励
- 如果已签到过，会提示"今日已签到"

## 定时任务说明

默认每天 UTC 时间 16:10（北京时间凌晨 0:10）执行签到。

如需修改时间，编辑 `.github/workflows/mcmain.yml` 文件中的 cron 表达式：
```yaml
schedule:
  - cron: "10 16 * * *"  # 修改这里的数字
```

Cron 表达式格式：`分 时 日 月 周`（UTC 时间）

## 常见问题

### Q: 提示"未找到 COOKIE 凭证"
A: 请检查是否正确配置了 GitHub Secrets，确保名称为 `COOKIE`（大写），值为完整的 token。

### Q: 提示"请求失败，响应代码：xxx"
A: 
- 401/403：token 已过期，请重新获取
- 400：可能是重复签到或参数错误
- 500/502：服务器暂时问题，稍后重试

### Q: token 多久会过期？
A: 通常 token 有效期为数天到数周不等，建议定期更新。如果发现签到失败，请重新获取 token。

### Q: 如何获取多个角色的签到？
A: 目前单账户支持一个角色。如需多角色签到，可以：
1. Fork 多个仓库，每个配置不同账号
2. 或者修改代码支持多账户循环

## 注意事项

⚠️ **重要提示：**
- 请勿将你的 token 和 devCode 分享给他人
- 本工具仅供学习交流使用
- 过度频繁调用 API 可能导致账号被限制
- 请遵守游戏规则，合理使用自动化工具

## 技术细节

- 使用 Python 3.10
- 依赖库：requests
- API 端点：api.kurobbs.com

## 许可证

MIT License

---

如有问题，请在 Issues 中反馈。
