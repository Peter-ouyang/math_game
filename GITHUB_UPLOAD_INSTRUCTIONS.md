# GitHub上传指南 - 儿童数字游戏库

## 步骤1：在GitHub上创建仓库

1. 登录GitHub账号
2. 点击右上角的"+"号，选择"New repository"
3. 填写仓库信息：
   - Repository name: `children-math-game`（或其他您喜欢的名称）
   - Description: 儿童数字游戏库，包含Python和微信小程序版本
   - 选择仓库类型：Public（公开）或Private（私有）
   - 点击"Create repository"

## 步骤2：添加远程仓库并推送代码

在本地仓库目录执行以下命令：

```bash
# 替换为您的GitHub用户名和仓库名
git remote add origin https://github.com/YOUR_USERNAME/children-math-game.git

# 推送代码到GitHub
git push -u origin master
```

## 步骤3：验证上传结果

1. 刷新GitHub仓库页面
2. 检查文件是否全部上传成功
3. 确认仓库内容与本地一致

## 仓库内容说明

### 主要文件

| 文件名 | 描述 |
|--------|------|
| `main.py` | Python版本的儿童数字游戏主程序 |
| `download_images.py` | 游戏图片下载脚本 |
| `test_game.py` | 游戏测试脚本 |
| `math_game_wx/` | 微信小程序版本的儿童数字游戏 |
| `.gitignore` | Git忽略文件配置 |

### 微信小程序目录结构

```
math_game_wx/
├── pages/             # 小程序页面
│   ├── game/          # 游戏主页面
│   ├── index/         # 首页
│   └── parent/        # 家长管理页面
├── utils/             # 工具函数
│   └── gameDataManager.js  # 游戏数据管理
├── app.js             # 小程序入口文件
├── app.json           # 小程序全局配置
└── app.wxss           # 小程序全局样式
```

## 注意事项

1. 如果您的GitHub账号开启了2FA（两步验证），需要使用Personal Access Token作为密码
2. 首次推送可能需要输入GitHub用户名和密码
3. 后续修改文件后，可以使用以下命令推送更新：
   ```bash
   git add .
   git commit -m "描述您的修改"
   git push
   ```

## 常见问题解决

### 问题1：推送失败，提示权限不足

**解决方法**：
- 检查GitHub用户名和密码是否正确
- 检查仓库是否设置为Private，而您没有权限访问
- 检查SSH密钥是否正确配置（如果使用SSH协议）

### 问题2：推送失败，提示"fatal: not a git repository"

**解决方法**：
- 确保您在正确的目录下执行命令
- 确保目录已经初始化git仓库（执行过`git init`）

### 问题3：推送失败，提示"error: failed to push some refs to"

**解决方法**：
- 先拉取远程仓库的最新代码：`git pull origin master`
- 解决冲突后再推送：`git push origin master`

## 后续维护建议

1. **添加README.md**：详细介绍游戏的功能、使用方法、安装步骤等
2. **添加LICENSE**：明确游戏的开源许可证
3. **完善文档**：添加开发文档、测试文档、用户手册等
4. **优化代码**：重构代码，提高代码的可读性和可维护性
5. **添加更多游戏功能**：开发更多的数学游戏模式和难度级别

祝您GitHub上传顺利！
