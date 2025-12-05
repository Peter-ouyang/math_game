// game.js
const app = getApp();
const gameDataManager = require('../../utils/gameDataManager');

Page({
  /**
   * 页面的初始数据
   */
  data: {
    formattedDuration: '00:00',
    progressPercentage: 0,
    score: 0,
    level: 1,
    currentCharacterEmoji: '🦸',
    currentCharacterName: '奥特曼',
    showFeedback: false,
    feedbackText: '',
    feedbackColor: '#ff6b6b',
    currentQuestion: '',
    answerOptions: [],
    animationContent: '',
    gameTimer: null,
    animationTimer: null
  },

  /**
   * 生命周期函数--监听页面加载
   */
  onLoad: function (options) {
    // 初始化游戏
    this.initGame();
  },

  /**
   * 生命周期函数--监听页面初次渲染完成
   */
  onReady: function () {
    // 页面渲染完成时的逻辑
  },

  /**
   * 生命周期函数--监听页面显示
   */
  onShow: function () {
    // 开始游戏时长计时器
    this.startGameTimer();
  },

  /**
   * 生命周期函数--监听页面隐藏
   */
  onHide: function () {
    // 停止游戏时长计时器
    this.stopGameTimer();
  },

  /**
   * 生命周期函数--监听页面卸载
   */
  onUnload: function () {
    // 停止所有计时器
    this.stopGameTimer();
    this.stopAnimationTimer();
  },
  
  /**
   * 初始化游戏
   */
  initGame: function() {
    // 重置游戏数据
    gameDataManager.resetGame();
    
    // 更新UI
    this.updateUI();
    
    // 生成第一个问题
    this.generateQuestion();
  },
  
  /**
   * 更新UI
   */
  updateUI: function() {
    // 计算进度百分比
    const progressPercentage = (gameDataManager.gameProgress / gameDataManager.totalQuestions) * 100;
    
    // 随机选择卡通人物
    const character = gameDataManager.getRandomCharacter();
    
    this.setData({
      score: gameDataManager.score,
      level: gameDataManager.level,
      progressPercentage: progressPercentage,
      currentCharacterEmoji: character.emoji,
      currentCharacterName: character.name
    });
  },
  
  /**
   * 开始游戏时长计时器
   */
  startGameTimer: function() {
    // 清除之前的计时器
    this.stopGameTimer();
    
    // 创建新的计时器
    this.data.gameTimer = setInterval(() => {
      const duration = gameDataManager.getGameDuration();
      const formattedDuration = gameDataManager.formatDuration(duration);
      
      // 更新游戏时长
      this.setData({
        formattedDuration: formattedDuration
      });
      
      // 检查游戏时长是否结束
      if (duration >= gameDataManager.gameDuration / 1000) {
        this.endGame();
      }
    }, 1000);
  },
  
  /**
   * 停止游戏时长计时器
   */
  stopGameTimer: function() {
    if (this.data.gameTimer) {
      clearInterval(this.data.gameTimer);
      this.data.gameTimer = null;
    }
  },
  
  /**
   * 生成问题
   */
  generateQuestion: function() {
    // 清空动画区域
    this.setData({
      animationContent: ''
    });
    
    // 生成新问题
    const questionData = gameDataManager.generateQuestion();
    
    // 更新UI
    this.setData({
      currentQuestion: questionData.question,
      answerOptions: questionData.options
    });
    
    // 播放动画
    this.playAnimation();
  },
  
  /**
   * 播放动画
   */
  playAnimation: function() {
    // 停止之前的动画计时器
    this.stopAnimationTimer();
    
    // 根据游戏模式选择动画
    if (gameDataManager.currentMode.includes('加减法')) {
      this.playArithmeticAnimation();
    } else if (gameDataManager.currentMode === '数字识别') {
      this.playNumberRecognitionAnimation();
    } else if (gameDataManager.currentMode === '形状认知') {
      this.playShapeRecognitionAnimation();
    } else if (gameDataManager.currentMode === '数字匹配') {
      this.playNumberMatchingAnimation();
    }
  },
  
  /**
   * 播放算术动画
   */
  playArithmeticAnimation: function() {
    let step = 0;
    const colors = ['🔴', '🟡', '🟢', '🔵', '🟣', '🟠'];
    
    // 解析问题，提取数字和操作符
    const question = gameDataManager.currentQuestion;
    const match = question.match(/(\d+)\s*([+\-])\s*(\d+)/);
    if (match) {
      const num1 = parseInt(match[1]);
      const operation = match[2];
      const num2 = parseInt(match[3]);
      const result = gameDataManager.correctAnswer;
      
      // 创建动画计时器
      this.data.animationTimer = setInterval(() => {
        step++;
        let animationContent = '';
        
        if (step === 1) {
          // 显示第一个数
          const dots1 = colors.slice(0, num1).join(' ');
          animationContent = dots1;
        } else if (step === 2) {
          // 显示完整表达式
          const dots1 = colors.slice(0, num1).join(' ');
          const dots2 = colors.slice(0, num2).join(' ');
          animationContent = `${dots1} ${operation} ${dots2} = ?`;
        } else if (step === 3) {
          // 显示结果
          const dots1 = colors.slice(0, num1).join(' ');
          const dots2 = colors.slice(0, num2).join(' ');
          const resultDots = colors.slice(0, result).join(' ');
          animationContent = `${dots1} ${operation} ${dots2} = ${resultDots}`;
          
          // 停止动画计时器
          this.stopAnimationTimer();
        }
        
        this.setData({
          animationContent: animationContent
        });
      }, 800);
    }
  },
  
  /**
   * 播放数字识别动画
   */
  playNumberRecognitionAnimation: function() {
    let step = 0;
    const colors = ['🔴', '🟡', '🟢', '🔵', '🟣', '🟠'];
    
    const number = gameDataManager.correctAnswer;
    
    // 创建动画计时器
    this.data.animationTimer = setInterval(() => {
      step++;
      let animationContent = '';
      
      if (step === 1) {
        // 显示数字
        animationContent = `数字: ${number}`;
      } else if (step === 2) {
        // 显示数字和对应的圆点
        const dots = colors.slice(0, number).join(' ');
        animationContent = `数字: ${number}\n${dots}`;
      } else if (step === 3) {
        // 显示完整信息
        const dots = colors.slice(0, number).join(' ');
        animationContent = `数字: ${number}\n${dots}\n答案: ${number}`;
        
        // 停止动画计时器
        this.stopAnimationTimer();
      }
      
      this.setData({
        animationContent: animationContent
      });
    }, 800);
  },
  
  /**
   * 播放形状认知动画
   */
  playShapeRecognitionAnimation: function() {
    let step = 0;
    
    // 形状列表
    const shapes = {
      "圆形": "🟢",
      "方形": "🟦",
      "三角形": "🔺",
      "星形": "⭐",
      "心形": "❤️"
    };
    
    const shapeName = gameDataManager.correctAnswer;
    const shapeEmoji = shapes[shapeName];
    
    // 创建动画计时器
    this.data.animationTimer = setInterval(() => {
      step++;
      let animationContent = '';
      
      if (step === 1) {
        // 显示形状
        animationContent = shapeEmoji;
      } else if (step === 2) {
        // 显示形状名称
        animationContent = `${shapeEmoji}\n形状: ${shapeName}`;
        
        // 停止动画计时器
        this.stopAnimationTimer();
      }
      
      this.setData({
        animationContent: animationContent
      });
    }, 800);
  },
  
  /**
   * 播放数字匹配动画
   */
  playNumberMatchingAnimation: function() {
    let step = 0;
    const colors = ['🔴', '🟡', '🟢', '🔵', '🟣', '🟠'];
    
    const number = gameDataManager.correctAnswer;
    
    // 创建动画计时器
    this.data.animationTimer = setInterval(() => {
      step++;
      let animationContent = '';
      
      if (step === 1) {
        // 显示圆点
        const dots = colors.slice(0, number).join(' ');
        animationContent = dots;
      } else if (step === 2) {
        // 显示对应的数字
        const dots = colors.slice(0, number).join(' ');
        animationContent = `${dots}\n对应的数字: ${number}`;
        
        // 停止动画计时器
        this.stopAnimationTimer();
      }
      
      this.setData({
        animationContent: animationContent
      });
    }, 800);
  },
  
  /**
   * 停止动画计时器
   */
  stopAnimationTimer: function() {
    if (this.data.animationTimer) {
      clearInterval(this.data.animationTimer);
      this.data.animationTimer = null;
    }
  },
  
  /**
   * 答案选择处理
   */
  onAnswerSelect: function(e) {
    const selectedAnswer = e.currentTarget.dataset.answer;
    
    // 检查答案
    const isCorrect = gameDataManager.checkAnswer(selectedAnswer);
    
    // 显示反馈
    this.showFeedback(isCorrect);
    
    // 更新UI
    this.updateUI();
    
    // 检查是否完成所有题目
    if (gameDataManager.gameProgress >= gameDataManager.totalQuestions) {
      // 延迟后返回主菜单
      setTimeout(() => {
        this.onGameComplete();
      }, 2000);
    } else {
      // 延迟后生成新问题
      setTimeout(() => {
        this.generateQuestion();
      }, 2000);
    }
  },
  
  /**
   * 显示反馈
   */
  showFeedback: function(isCorrect) {
    let feedbackText = '';
    let feedbackColor = '';
    
    if (isCorrect) {
      feedbackText = '🎉 太棒了！';
      feedbackColor = '#ff6b6b';
    } else {
      feedbackText = '💪 再试一次！';
      feedbackColor = '#48dbfb';
    }
    
    this.setData({
      showFeedback: true,
      feedbackText: feedbackText,
      feedbackColor: feedbackColor
    });
    
    // 2秒后隐藏反馈
    setTimeout(() => {
      this.setData({
        showFeedback: false
      });
    }, 2000);
  },
  
  /**
   * 游戏完成
   */
  onGameComplete: function() {
    // 显示完成信息
    wx.showModal({
      title: '游戏完成',
      content: `恭喜你完成了所有题目！\n\n得分: ${gameDataManager.score}\n等级: ${gameDataManager.level}`,
      showCancel: false,
      success: (res) => {
        if (res.confirm) {
          // 返回主菜单
          this.onMainMenu();
        }
      }
    });
  },
  
  /**
   * 游戏结束
   */
  endGame: function() {
    // 停止计时器
    this.stopGameTimer();
    
    // 显示结束信息
    wx.showModal({
      title: '游戏结束',
      content: `游戏时间到！\n\n得分: ${gameDataManager.score}\n等级: ${gameDataManager.level}`,
      showCancel: false,
      success: (res) => {
        if (res.confirm) {
          // 返回主菜单
          this.onMainMenu();
        }
      }
    });
  },
  
  /**
   * 返回主菜单
   */
  onMainMenu: function() {
    wx.navigateBack({
      delta: 1
    });
  },
  
  /**
   * 重新开始游戏
   */
  onResetGame: function() {
    wx.showModal({
      title: '确认重新开始',
      content: '确定要重新开始游戏吗？当前进度将会丢失。',
      success: (res) => {
        if (res.confirm) {
          // 初始化游戏
          this.initGame();
        }
      }
    });
  },
  
  /**
   * 跳转到家长监控页面
   */
  onParentMonitor: function() {
    wx.navigateTo({
      url: '/pages/parent/parent',
      success: function() {
        console.log('跳转到家长监控页面成功');
      },
      fail: function(error) {
        console.error('跳转到家长监控页面失败:', error);
      }
    });
  }
})