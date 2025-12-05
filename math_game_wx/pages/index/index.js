// index.js
const app = getApp();
const gameDataManager = require('../../utils/gameDataManager');

Page({
  /**
   * 页面的初始数据
   */
  data: {
    gameModes: [
      "数字识别",
      "形状认知",
      "数字匹配",
      "10以内加减法",
      "20以内加减法"
    ]
  },

  /**
   * 生命周期函数--监听页面加载
   */
  onLoad: function (options) {
    // 页面加载时的初始化逻辑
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
    // 页面显示时的逻辑
  },

  /**
   * 生命周期函数--监听页面隐藏
   */
  onHide: function () {
    // 页面隐藏时的逻辑
  },

  /**
   * 生命周期函数--监听页面卸载
   */
  onUnload: function () {
    // 页面卸载时的逻辑
  },

  /**
   * 游戏模式选择
   */
  onGameModeSelect: function(e) {
    const selectedMode = e.currentTarget.dataset.mode;
    
    // 设置当前游戏模式
    gameDataManager.currentMode = selectedMode;
    
    // 记录游戏模式到家长数据
    if (!gameDataManager.parentData.gameMode.includes(selectedMode)) {
      gameDataManager.parentData.gameMode.push(selectedMode);
    }
    
    // 重置游戏数据
    gameDataManager.resetGame();
    
    // 跳转到游戏页面
    wx.navigateTo({
      url: '/pages/game/game',
      success: function() {
        console.log('跳转到游戏页面成功');
      },
      fail: function(error) {
        console.error('跳转到游戏页面失败:', error);
      }
    });
  },
  
  /**
   * 家长监控入口
   */
  onParentMonitor: function() {
    // 跳转到家长监控页面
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