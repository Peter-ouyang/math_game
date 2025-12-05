// app.js
App({
  onLaunch() {
    // 初始化游戏数据
    this.globalData = {
      score: 0,
      level: 1,
      questionCount: 0,
      gameDuration: 10 * 60, // 10分钟
      characters: ["奥特曼", "小马宝莉", "小猪佩奇", "哪吒"],
      characterEmojis: {
        "奥特曼": "🦸",
        "小马宝莉": "🦄",
        "小猪佩奇": "🐷",
        "哪吒": "🧒"
      },
      gameModes: [
        "数字识别",
        "形状认知",
        "数字匹配",
        "10以内加减法",
        "20以内加减法"
      ],
      parentData: {
        startTime: new Date().toLocaleString(),
        gameMode: [],
        correctAnswers: 0,
        totalAnswers: 0,
        duration: 0
      }
    }
  },
  
  globalData: {}
})