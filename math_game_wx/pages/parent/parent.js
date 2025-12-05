// parent.js
const app = getApp();
const gameDataManager = require('../../utils/gameDataManager');

Page({
  /**
   * 页面的初始数据
   */
  data: {
    parentData: {
      startTime: new Date().toLocaleString(),
      gameMode: [],
      correctAnswers: 0,
      totalAnswers: 0,
      duration: 0
    },
    formattedDuration: '00:00',
    accuracy: 0
  },

  /**
   * 生命周期函数--监听页面加载
   */
  onLoad: function (options) {
    // 页面加载时更新数据
    this.updateParentData();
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
    // 页面显示时更新数据
    this.updateParentData();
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
   * 更新家长监控数据
   */
  updateParentData: function() {
    // 获取最新的家长监控数据
    const parentData = gameDataManager.updateParentData();
    
    // 计算正确率
    let accuracy = 0;
    if (parentData.totalAnswers > 0) {
      accuracy = Math.round((parentData.correctAnswers / parentData.totalAnswers) * 100);
    }
    
    // 格式化游戏时长
    const formattedDuration = gameDataManager.formatDuration(parentData.duration);
    
    // 更新UI
    this.setData({
      parentData: parentData,
      formattedDuration: formattedDuration,
      accuracy: accuracy
    });
  },
  
  /**
   * 返回游戏
   */
  onBackGame: function() {
    wx.navigateBack({
      delta: 1
    });
  },
  
  /**
   * 返回主菜单
   */
  onBackMain: function() {
    wx.navigateBack({
      delta: 2
    });
  }
})