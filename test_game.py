import sys
import unittest
from PyQt5.QtWidgets import QApplication
from main import MathGame

class TestMathGame(unittest.TestCase):
    def setUp(self):
        # 创建应用程序实例
        self.app = QApplication(sys.argv)
        # 创建游戏实例
        self.game = MathGame()
    
    def test_generate_question(self):
        """测试生成问题的功能"""
        # 生成问题
        self.game.generate_question()
        
        # 检查问题标签不为空
        self.assertNotEqual(self.game.question_label.text(), "")
        
        # 检查答案按钮数量正确
        self.assertEqual(len(self.game.answer_buttons), 3)
        
        # 检查所有按钮都有文本
        for button in self.game.answer_buttons:
            self.assertNotEqual(button.text(), "")
    
    def test_check_answer(self):
        """测试检查答案的功能"""
        # 手动设置一个问题和答案
        self.game.correct_answer = 5
        
        # 模拟点击正确答案按钮
        self.game.answer_buttons[0].setText(str(self.game.correct_answer))
        self.game.answer_buttons[0].click()
        
        # 检查分数增加
        self.assertEqual(self.game.score, 10)
    
    def test_reset_game(self):
        """测试重置游戏的功能"""
        # 先玩一会儿游戏
        self.game.score = 50
        self.game.level = 3
        self.game.question_count = 10
        
        # 重置游戏
        self.game.reset_game()
        
        # 检查游戏数据是否重置
        self.assertEqual(self.game.score, 0)
        self.assertEqual(self.game.level, 1)
        self.assertEqual(self.game.question_count, 0)
    
    def tearDown(self):
        # 关闭游戏窗口
        self.game.close()
        # 退出应用程序
        sys.exit(self.app.exec_())

if __name__ == "__main__":
    unittest.main()