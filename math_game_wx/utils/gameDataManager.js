// gameDataManager.js

// 游戏数据管理类
class GameDataManager {
  constructor() {
    this.score = 0;
    this.level = 1;
    this.questionCount = 0;
    this.gameProgress = 0;
    this.totalQuestions = 20; // 每轮游戏的题目数量
    this.startTime = Date.now();
    this.gameDuration = 10 * 60 * 1000; // 10分钟，毫秒
    
    // 卡通人物列表
    this.characters = ["奥特曼", "小马宝莉", "小猪佩奇", "哪吒"];
    this.characterEmojis = {
      "奥特曼": "🦸",
      "小马宝莉": "🦄",
      "小猪佩奇": "🐷",
      "哪吒": "🧒"
    };
    
    // 游戏模式
    this.gameModes = [
      "数字识别",
      "形状认知",
      "数字匹配",
      "10以内加减法",
      "20以内加减法"
    ];
    
    // 当前游戏模式
    this.currentMode = "10以内加减法";
    
    // 当前问题数据
    this.currentQuestion = null;
    this.correctAnswer = null;
    this.answerOptions = [];
    
    // 家长监控数据
    this.parentData = {
      startTime: new Date().toLocaleString(),
      gameMode: [],
      correctAnswers: 0,
      totalAnswers: 0,
      duration: 0
    };
  }
  
  // 重置游戏数据
  resetGame() {
    this.score = 0;
    this.level = 1;
    this.questionCount = 0;
    this.gameProgress = 0;
    this.startTime = Date.now();
    this.currentQuestion = null;
    this.correctAnswer = null;
    this.answerOptions = [];
    
    // 重置家长监控数据
    this.parentData = {
      startTime: new Date().toLocaleString(),
      gameMode: [],
      correctAnswers: 0,
      totalAnswers: 0,
      duration: 0
    };
  }
  
  // 更新分数
  updateScore(isCorrect) {
    if (isCorrect) {
      this.score += 10;
      this.parentData.correctAnswers += 1;
    }
    this.questionCount += 1;
    this.parentData.totalAnswers += 1;
    
    // 更新等级
    if (this.questionCount % 5 === 0) {
      this.level += 1;
    }
    
    // 更新游戏进度
    this.gameProgress += 1;
  }
  
  // 生成问题
  generateQuestion() {
    // 根据游戏模式生成问题
    switch (this.currentMode) {
      case "数字识别":
        return this.generateNumberRecognitionQuestion();
      case "形状认知":
        return this.generateShapeRecognitionQuestion();
      case "数字匹配":
        return this.generateNumberMatchingQuestion();
      case "10以内加减法":
        return this.generateArithmeticQuestion(10);
      case "20以内加减法":
        return this.generateArithmeticQuestion(20);
      default:
        return this.generateArithmeticQuestion(10);
    }
  }
  
  // 生成数字识别问题
  generateNumberRecognitionQuestion() {
    // 生成1-20之间的随机数字
    this.correctAnswer = Math.floor(Math.random() * 20) + 1;
    
    // 显示问题
    this.currentQuestion = `请选择数字: ${this.correctAnswer}`;
    
    // 生成答案选项
    this.answerOptions = [this.correctAnswer];
    while (this.answerOptions.length < 3) {
      const wrongAnswer = Math.floor(Math.random() * 20) + 1;
      if (!this.answerOptions.includes(wrongAnswer)) {
        this.answerOptions.push(wrongAnswer);
      }
    }
    
    // 打乱答案顺序
    this.shuffleArray(this.answerOptions);
    
    return {
      question: this.currentQuestion,
      options: this.answerOptions,
      correctAnswer: this.correctAnswer
    };
  }
  
  // 生成形状认知问题
  generateShapeRecognitionQuestion() {
    // 形状列表
    const shapes = {
      "圆形": "🟢",
      "方形": "🟦",
      "三角形": "🔺",
      "星形": "⭐",
      "心形": "❤️"
    };
    
    // 随机选择形状
    const shapeEntries = Object.entries(shapes);
    const [shapeName, shapeEmoji] = shapeEntries[Math.floor(Math.random() * shapeEntries.length)];
    this.correctAnswer = shapeName;
    
    // 显示问题
    this.currentQuestion = `请选择: ${shapeEmoji}`;
    
    // 生成答案选项
    this.answerOptions = [shapeName];
    while (this.answerOptions.length < 3) {
      const [wrongShape] = shapeEntries[Math.floor(Math.random() * shapeEntries.length)];
      if (!this.answerOptions.includes(wrongShape)) {
        this.answerOptions.push(wrongShape);
      }
    }
    
    // 打乱答案顺序
    this.shuffleArray(this.answerOptions);
    
    return {
      question: this.currentQuestion,
      options: this.answerOptions,
      correctAnswer: this.correctAnswer
    };
  }
  
  // 生成数字匹配问题
  generateNumberMatchingQuestion() {
    // 生成1-10之间的随机数字
    this.correctAnswer = Math.floor(Math.random() * 10) + 1;
    
    // 显示问题
    const dots = "● ".repeat(this.correctAnswer).trim();
    this.currentQuestion = `请选择对应的数字: ${dots}`;
    
    // 生成答案选项
    this.answerOptions = [this.correctAnswer];
    while (this.answerOptions.length < 3) {
      const wrongAnswer = Math.floor(Math.random() * 10) + 1;
      if (!this.answerOptions.includes(wrongAnswer)) {
        this.answerOptions.push(wrongAnswer);
      }
    }
    
    // 打乱答案顺序
    this.shuffleArray(this.answerOptions);
    
    return {
      question: this.currentQuestion,
      options: this.answerOptions,
      correctAnswer: this.correctAnswer
    };
  }
  
  // 生成算术问题
  generateArithmeticQuestion(maxNum) {
    // 随机选择运算类型
    const operation = Math.random() > 0.5 ? "+" : "-";
    let num1, num2, result;
    
    if (operation === "+") {
      // 加法
      num1 = Math.floor(Math.random() * maxNum) + 1;
      num2 = Math.floor(Math.random() * (maxNum - num1)) + 1;
      result = num1 + num2;
    } else {
      // 减法，确保结果为正数
      num1 = Math.floor(Math.random() * maxNum) + 1;
      num2 = Math.floor(Math.random() * num1) + 1;
      result = num1 - num2;
    }
    
    // 显示问题
    this.currentQuestion = `${num1} ${operation} ${num2} = ?`;
    this.correctAnswer = result;
    
    // 生成答案选项
    this.answerOptions = [result];
    while (this.answerOptions.length < 3) {
      const wrongAnswer = result + Math.floor(Math.random() * 11) - 5;
      if (!this.answerOptions.includes(wrongAnswer) && wrongAnswer >= 0) {
        this.answerOptions.push(wrongAnswer);
      }
    }
    
    // 打乱答案顺序
    this.shuffleArray(this.answerOptions);
    
    return {
      question: this.currentQuestion,
      options: this.answerOptions,
      correctAnswer: this.correctAnswer
    };
  }
  
  // 检查答案
  checkAnswer(selectedAnswer) {
    const isCorrect = selectedAnswer === this.correctAnswer;
    this.updateScore(isCorrect);
    return isCorrect;
  }
  
  // 更新游戏进度
  updateProgress() {
    this.gameProgress += 1;
    
    // 检查是否完成所有题目
    if (this.gameProgress >= this.totalQuestions) {
      // 完成一轮游戏
      return true;
    }
    return false;
  }
  
  // 获取游戏时长
  getGameDuration() {
    const elapsed = Date.now() - this.startTime;
    return Math.floor(elapsed / 1000); // 秒
  }
  
  // 格式化时长
  formatDuration(seconds) {
    const minutes = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${minutes.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
  }
  
  // 更新家长监控数据
  updateParentData() {
    this.parentData.duration = this.getGameDuration();
    if (!this.parentData.gameMode.includes(this.currentMode)) {
      this.parentData.gameMode.push(this.currentMode);
    }
    return this.parentData;
  }
  
  // 打乱数组顺序
  shuffleArray(array) {
    for (let i = array.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [array[i], array[j]] = [array[j], array[i]];
    }
  }
  
  // 随机选择卡通人物
  getRandomCharacter() {
    const character = this.characters[Math.floor(Math.random() * this.characters.length)];
    const emoji = this.characterEmojis[character];
    return { name: character, emoji: emoji };
  }
}

// 导出单例实例
module.exports = new GameDataManager();