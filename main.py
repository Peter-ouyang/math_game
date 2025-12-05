import sys
import random
import time
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QGridLayout, QStackedWidget, QMessageBox,
    QProgressBar, QTextEdit
)
from PyQt5.QtCore import Qt, QTimer, QSize
from PyQt5.QtGui import QPixmap, QPainter, QBrush, QColor, QPen, QFont, QIcon

class MathGame(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("数学学习小游戏")
        self.setGeometry(100, 100, 900, 800)  # 修改窗口大小为900x800
        self.setStyleSheet("background-color: #f0f8ff;")
        self.setFixedSize(900, 800)  # 固定窗口大小，不允许调整
        
        # 游戏数据
        self.score = 0
        self.level = 1
        self.question_count = 0
        self.start_time = time.time()
        self.game_duration = 10 * 60  # 10分钟
        
        # 卡通人物列表
        self.characters = ["奥特曼", "小马宝莉", "小猪佩奇", "哪吒"]
        self.character_emojis = {
            "奥特曼": "🦸",
            "小马宝莉": "🦄",
            "小猪佩奇": "🐷",
            "哪吒": "🧒"
        }
        
        # 动画相关
        self.animation_step = 0
        self.animation_timer = QTimer()
        self.animation_timer.timeout.connect(self.update_animation)
        self.animation_speed = 300  # 动画速度，毫秒
        
        # 游戏模式
        self.game_modes = [
            "数字识别",
            "形状认知",
            "数字匹配",
            "10以内加减法",
            "20以内加减法"
        ]
        
        # 当前游戏模式
        self.current_mode = "10以内加减法"
        
        # 游戏进度
        self.game_progress = 0
        self.total_questions = 20  # 每轮游戏的题目数量
        
        # 初始化UI
        self.init_ui()
        
        # 显示主菜单
        self.show_main_menu()
        
        # 启动游戏时长定时器
        self.duration_timer = QTimer()
        self.duration_timer.timeout.connect(self.check_game_duration)
        self.duration_timer.start(1000)  # 每秒检查一次
        
        # 家长监控数据
        self.parent_data = {
            "start_time": time.strftime("%Y-%m-%d %H:%M:%S"),
            "game_mode": [],
            "correct_answers": 0,
            "total_answers": 0,
            "duration": 0
        }
    
    def init_ui(self):
        # 中心部件
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        
        # 主布局
        self.main_layout = QGridLayout(self.central_widget)
        self.main_layout.setContentsMargins(20, 20, 20, 20)
        self.main_layout.setSpacing(20)  # 增加整体行间距
        # 调整最后两行之间的间距
        self.main_layout.setRowMinimumHeight(7, 30)  # 倒数第二行（答案按钮行）最小高度
        self.main_layout.setRowMinimumHeight(8, 30)  # 最后一行（操作按钮行）最小高度
        
        # 标题 - 第0行，跨5列
        self.title_label = QLabel("数学学习小游戏")
        self.title_label.setFont(QFont("Arial", 24, QFont.Bold))
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setStyleSheet("color: #ff6b6b;")
        self.main_layout.addWidget(self.title_label, 0, 0, 1, 5)
        
        # 游戏时长显示 - 第1行，第0-1列（居中）
        self.duration_label = QLabel("游戏时长: 00:00")
        self.duration_label.setFont(QFont("Arial", 14))
        self.duration_label.setAlignment(Qt.AlignLeft)
        self.duration_label.setStyleSheet("color: #666;")
        self.main_layout.addWidget(self.duration_label, 1, 0, 1, 2)
        
        # 游戏进度条 - 第2行，跨5列
        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, self.total_questions)
        self.progress_bar.setValue(0)
        self.progress_bar.setStyleSheet(
            "QProgressBar { height: 20px; border-radius: 10px; background-color: #e0e0e0; }"
            "QProgressBar::chunk { background-color: #4ecdc4; border-radius: 10px; }"
        )
        self.main_layout.addWidget(self.progress_bar, 2, 0, 1, 5)
        
        # 分数显示 - 第3行，跨5列
        self.score_label = QLabel(f"得分: {self.score}  等级: {self.level}")
        self.score_label.setFont(QFont("Arial", 20, QFont.Bold))
        self.score_label.setAlignment(Qt.AlignCenter)
        self.score_label.setStyleSheet(
            "color: #4ecdc4; background-color: white; border-radius: 15px; padding: 10px 20px; border: 2px solid #4ecdc4;"
        )
        self.main_layout.addWidget(self.score_label, 3, 0, 1, 5)
        
        # 卡通人物显示区域 - 第5行，第0列（居左）
        self.character_label = QLabel()
        self.character_label.setFixedSize(150, 150)
        self.character_label.setAlignment(Qt.AlignCenter)
        self.character_label.setStyleSheet(
            "background-color: white; border-radius: 75px; border: 3px solid #ff6b6b;"
        )
        self.main_layout.addWidget(self.character_label, 5, 0, 1, 1, Qt.AlignLeft)
        
        # 问题显示 - 第6行，跨5列
        self.question_label = QLabel()
        self.question_label.setFont(QFont("Arial", 36, QFont.Bold))
        self.question_label.setAlignment(Qt.AlignCenter)
        self.question_label.setStyleSheet(
            "color: #95e1d3; background-color: white; border-radius: 20px; padding: 20px 40px; border: 3px solid #95e1d3;"
        )
        self.main_layout.addWidget(self.question_label, 6, 0, 1, 5)
        
        # 动画显示区域 - 第7行，跨5列
        self.animation_label = QLabel()
        self.animation_label.setFixedSize(860, 200)  # 调整动画区域宽度适应新窗口
        self.animation_label.setAlignment(Qt.AlignCenter)
        self.animation_label.setStyleSheet(
            "background-color: white; border-radius: 20px; border: 3px solid #95e1d3;"
        )
        self.main_layout.addWidget(self.animation_label, 7, 0, 1, 5)
        
        # 操作按钮布局 - 第1行，第2-4列（居右）
        self.operation_buttons_layout = QHBoxLayout()
        self.operation_buttons_layout.setSpacing(15)
        self.operation_buttons_layout.setAlignment(Qt.AlignRight)
        
        # 主菜单按钮
        self.menu_button = QPushButton("主菜单")
        self.menu_button.setFont(QFont("Arial", 14, QFont.Bold))
        self.menu_button.setFixedSize(120, 40)
        self.menu_button.setStyleSheet(
            "QPushButton { background-color: #4ecdc4; color: white; border-radius: 12px; border: 2px solid #4ecdc4; }"
            "QPushButton:hover { background-color: #26de81; border-color: #26de81; }"
        )
        self.menu_button.clicked.connect(self.show_main_menu)
        self.operation_buttons_layout.addWidget(self.menu_button)
        
        # 重新开始按钮
        self.reset_button = QPushButton("重新开始")
        self.reset_button.setFont(QFont("Arial", 14, QFont.Bold))
        self.reset_button.setFixedSize(120, 40)
        self.reset_button.setStyleSheet(
            "QPushButton { background-color: #ff6b6b; color: white; border-radius: 12px; border: 2px solid #ff6b6b; }"
            "QPushButton:hover { background-color: #ee5a24; border-color: #ee5a24; }"
        )
        self.reset_button.clicked.connect(self.reset_game)
        self.operation_buttons_layout.addWidget(self.reset_button)
        
        # 家长监控按钮
        self.parent_button = QPushButton("家长监控")
        self.parent_button.setFont(QFont("Arial", 14, QFont.Bold))
        self.parent_button.setFixedSize(120, 40)
        self.parent_button.setStyleSheet(
            "QPushButton { background-color: #feca57; color: white; border-radius: 12px; border: 2px solid #feca57; }"
            "QPushButton:hover { background-color: #ff9ff3; border-color: #ff9ff3; }"
        )
        self.parent_button.clicked.connect(self.show_parent_monitor)
        self.operation_buttons_layout.addWidget(self.parent_button)
        
        self.main_layout.addLayout(self.operation_buttons_layout, 1, 2, 1, 3)
        
        # 答案按钮布局 - 第8行，跨5列
        self.buttons_layout = QHBoxLayout()
        self.buttons_layout.setSpacing(20)
        self.buttons_layout.setAlignment(Qt.AlignCenter)
        
        self.answer_buttons = []
        for i in range(3):
            button = QPushButton()
            button.setFont(QFont("Arial", 24, QFont.Bold))
            button.setFixedSize(180, 100)
            button.setStyleSheet(
                "QPushButton { background-color: #feca57; color: white; border-radius: 20px; border: 3px solid #feca57; padding: 15px; }"
                "QPushButton:hover { background-color: #ff9ff3; border-color: #ff9ff3; }"
                "QPushButton:pressed { background-color: #ff6b6b; border-color: #ff6b6b; }"
            )
            button.clicked.connect(self.check_answer)
            self.buttons_layout.addWidget(button)
            self.answer_buttons.append(button)
        
        self.main_layout.addLayout(self.buttons_layout, 8, 0, 1, 5)
        
        # 反馈标签 - 第4行，跨5列（垂直居中显示，与动画标签大小一致）
        self.feedback_label = QLabel()
        self.feedback_label.setFixedSize(860, 200)  # 与动画标签大小一致
        self.feedback_label.setFont(QFont("Arial", 24, QFont.Bold))
        self.feedback_label.setAlignment(Qt.AlignCenter)  # 水平和垂直居中
        self.feedback_label.setStyleSheet(
            "color: #ff6b6b; background-color: white; border-radius: 20px; border: 3px solid #ff6b6b;"
        )
        self.feedback_label.hide()
        self.main_layout.addWidget(self.feedback_label, 4, 0, 1, 5, Qt.AlignCenter)
        
        # 主菜单界面
        self.main_menu_widget = QWidget()
        self.main_menu_layout = QVBoxLayout(self.main_menu_widget)
        self.main_menu_layout.setAlignment(Qt.AlignCenter)
        self.main_menu_layout.setSpacing(20)
        
        # 主菜单标题
        menu_title = QLabel("选择游戏模式")
        menu_title.setFont(QFont("Arial", 28, QFont.Bold))
        menu_title.setAlignment(Qt.AlignCenter)
        menu_title.setStyleSheet("color: #ff6b6b;")
        self.main_menu_layout.addWidget(menu_title)
        
        # 游戏模式按钮网格
        menu_grid = QGridLayout()
        menu_grid.setSpacing(20)
        menu_grid.setAlignment(Qt.AlignCenter)
        
        self.menu_buttons = []
        for i, mode in enumerate(self.game_modes):
            button = QPushButton(mode)
            button.setFont(QFont("Arial", 20, QFont.Bold))
            button.setFixedSize(300, 80)
            button.setStyleSheet(
                "QPushButton { background-color: #feca57; color: white; border-radius: 20px; border: 3px solid #feca57; padding: 15px; }"
                "QPushButton:hover { background-color: #ff9ff3; border-color: #ff9ff3; }"
                "QPushButton:pressed { background-color: #ff6b6b; border-color: #ff6b6b; }"
            )
            button.clicked.connect(lambda checked, m=mode: self.select_game_mode(m))
            menu_grid.addWidget(button, i // 2, i % 2)
            self.menu_buttons.append(button)
        
        self.main_menu_layout.addLayout(menu_grid)
        
        # 家长监控界面
        self.parent_widget = QWidget()
        self.parent_layout = QVBoxLayout(self.parent_widget)
        self.parent_layout.setSpacing(20)
        
        # 家长监控标题
        parent_title = QLabel("家长监控")
        parent_title.setFont(QFont("Arial", 24, QFont.Bold))
        parent_title.setAlignment(Qt.AlignCenter)
        parent_title.setStyleSheet("color: #ff6b6b;")
        self.parent_layout.addWidget(parent_title)
        
        # 监控数据显示
        self.parent_data_text = QTextEdit()
        self.parent_data_text.setReadOnly(True)
        self.parent_data_text.setFont(QFont("Arial", 12))
        self.parent_data_text.setStyleSheet(
            "background-color: white; border-radius: 10px; border: 1px solid #ddd;"
        )
        self.parent_data_text.setFixedSize(700, 300)
        self.parent_layout.addWidget(self.parent_data_text, alignment=Qt.AlignCenter)
        
        # 返回按钮
        back_button = QPushButton("返回游戏")
        back_button.setFont(QFont("Arial", 18, QFont.Bold))
        back_button.setFixedSize(200, 50)
        back_button.setStyleSheet(
            "QPushButton { background-color: #4ecdc4; color: white; border-radius: 15px; border: 3px solid #4ecdc4; }"
            "QPushButton:hover { background-color: #26de81; border-color: #26de81; }"
        )
        back_button.clicked.connect(self.hide_parent_monitor)
        self.parent_layout.addWidget(back_button, alignment=Qt.AlignCenter)
        
        # 初始隐藏所有游戏界面组件
        self.hide_game_components()
        
        # 显示主菜单
        self.main_menu_widget.show()
        self.main_layout.addWidget(self.main_menu_widget, 0, 0, 10, 5)  # 主菜单占满整个布局
        
        # 家长监控界面初始隐藏
        self.parent_widget.hide()
        self.main_layout.addWidget(self.parent_widget, 0, 0, 10, 5)  # 家长监控界面占满整个布局
    
    def hide_game_components(self):
        """隐藏游戏组件"""
        self.duration_label.hide()
        self.progress_bar.hide()
        self.score_label.hide()
        self.character_label.hide()
        self.question_label.hide()
        self.animation_label.hide()
        for button in self.answer_buttons:
            button.hide()
        # 隐藏操作按钮
        self.menu_button.hide()
        self.reset_button.hide()
        self.parent_button.hide()
        self.feedback_label.hide()
    
    def show_game_components(self):
        """显示游戏组件"""
        self.duration_label.show()
        self.progress_bar.show()
        self.score_label.show()
        self.character_label.show()
        self.question_label.show()
        self.animation_label.show()
        for button in self.answer_buttons:
            button.show()
        # 显示操作按钮
        self.menu_button.show()
        self.reset_button.show()
        self.parent_button.show()
    
    def show_main_menu(self):
        """显示主菜单"""
        # 隐藏游戏组件
        self.hide_game_components()
        
        # 显示主菜单
        self.main_menu_widget.show()
    
    def hide_main_menu(self):
        """隐藏主菜单"""
        self.main_menu_widget.hide()
        
        # 显示游戏组件
        self.show_game_components()
    
    def select_game_mode(self, mode):
        """选择游戏模式"""
        self.current_mode = mode
        self.hide_main_menu()
        self.reset_game()
        self.generate_question()
        
        # 记录游戏模式
        if mode not in self.parent_data["game_mode"]:
            self.parent_data["game_mode"].append(mode)
    
    def show_parent_monitor(self):
        """显示家长监控界面"""
        # 更新家长监控数据
        self.update_parent_data()
        
        # 隐藏游戏组件
        self.hide_game_components()
        
        # 显示家长监控界面
        self.parent_widget.show()
    
    def hide_parent_monitor(self):
        """隐藏家长监控界面"""
        self.parent_widget.hide()
        
        # 显示游戏组件
        self.show_game_components()
    
    def update_parent_data(self):
        """更新家长监控数据"""
        self.parent_data["duration"] = int(time.time() - self.start_time)
        
        # 格式化数据
        data_text = f"游戏开始时间: {self.parent_data['start_time']}\n"
        data_text += f"当前游戏时长: {self.format_duration(self.parent_data['duration'])}\n"
        data_text += f"游戏模式: {', '.join(self.parent_data['game_mode'])}\n"
        data_text += f"正确答案: {self.parent_data['correct_answers']}\n"
        data_text += f"总答案数: {self.parent_data['total_answers']}\n"
        if self.parent_data['total_answers'] > 0:
            accuracy = (self.parent_data['correct_answers'] / self.parent_data['total_answers']) * 100
            data_text += f"正确率: {accuracy:.1f}%\n"
        
        self.parent_data_text.setPlainText(data_text)
    
    def format_duration(self, seconds):
        """格式化时长"""
        minutes = seconds // 60
        secs = seconds % 60
        return f"{minutes:02d}:{secs:02d}"
    
    def check_game_duration(self):
        """检查游戏时长"""
        elapsed = int(time.time() - self.start_time)
        self.duration_label.setText(f"游戏时长: {self.format_duration(elapsed)}")
        
        # 更新家长数据
        self.parent_data["duration"] = elapsed
        
        # 检查是否超过游戏时长
        if elapsed >= self.game_duration:
            self.end_game()
    
    def end_game(self):
        """结束游戏"""
        # 停止定时器
        self.duration_timer.stop()
        
        # 显示游戏结束信息
        msg_box = QMessageBox()
        msg_box.setWindowTitle("游戏结束")
        msg_box.setText(f"游戏时间到！\n\n得分: {self.score}\n等级: {self.level}\n正确率: {(self.parent_data['correct_answers'] / self.parent_data['total_answers'] * 100 if self.parent_data['total_answers'] > 0 else 0):.1f}%")
        msg_box.setIcon(QMessageBox.Information)
        msg_box.exec_()
        
        # 返回主菜单
        self.show_main_menu()
    
    def update_progress(self):
        """更新游戏进度"""
        self.game_progress += 1
        self.progress_bar.setValue(self.game_progress)
        
        # 检查是否完成所有题目
        if self.game_progress >= self.total_questions:
            # 完成一轮游戏，返回主菜单
            self.show_main_menu()
            
            # 显示完成信息
            msg_box = QMessageBox()
            msg_box.setWindowTitle("游戏完成")
            msg_box.setText(f"恭喜你完成了所有题目！\n\n得分: {self.score}\n等级: {self.level}")
            msg_box.setIcon(QMessageBox.Information)
            msg_box.exec_()
            
            # 重置游戏进度
            self.game_progress = 0
            self.progress_bar.setValue(0)
    
    def generate_question(self):
        # 清空动画区域
        self.animation_label.setText("")
        
        # 随机选择卡通人物
        self.current_character = random.choice(self.characters)
        emoji = self.character_emojis[self.current_character]
        self.character_label.setText(f"<font size='10'>{emoji}</font><br><font size='5'>{self.current_character}</font>")
        
        # 根据游戏模式生成问题
        if self.current_mode == "数字识别":
            # 数字识别游戏
            self.generate_number_recognition_question()
        elif self.current_mode == "形状认知":
            # 形状认知游戏
            self.generate_shape_recognition_question()
        elif self.current_mode == "数字匹配":
            # 数字匹配游戏
            self.generate_number_matching_question()
        elif self.current_mode == "10以内加减法":
            # 10以内加减法
            self.generate_arithmetic_question(10)
        elif self.current_mode == "20以内加减法":
            # 20以内加减法
            self.generate_arithmetic_question(20)
        
        # 开始动画
        self.start_animation()
    
    def generate_number_recognition_question(self):
        """生成数字识别问题"""
        # 生成1-20之间的随机数字
        self.correct_answer = random.randint(1, 20)
        
        # 显示问题
        self.question_label.setText(f"请选择数字: {self.correct_answer}")
        
        # 生成答案选项
        answers = [self.correct_answer]
        while len(answers) < 3:
            wrong_answer = random.randint(1, 20)
            if wrong_answer not in answers:
                answers.append(wrong_answer)
        
        # 打乱答案顺序
        random.shuffle(answers)
        
        # 设置按钮文本
        for i in range(3):
            self.answer_buttons[i].setText(str(answers[i]))
            self.answer_buttons[i].setEnabled(True)
        
        # 保存问题数据
        self.current_num1 = self.correct_answer
        self.current_num2 = 0
        self.current_operation = "识别"
    
    def generate_shape_recognition_question(self):
        """生成形状认知问题"""
        # 形状列表
        shapes = {
            "圆形": "🟢",
            "方形": "🟦",
            "三角形": "🔺",
            "星形": "⭐",
            "心形": "❤️"
        }
        
        # 随机选择形状
        shape_name, shape_emoji = random.choice(list(shapes.items()))
        self.correct_answer = shape_name
        
        # 显示问题
        self.question_label.setText(f"请选择: {shape_emoji}")
        
        # 生成答案选项
        answers = [shape_name]
        while len(answers) < 3:
            wrong_shape = random.choice(list(shapes.keys()))
            if wrong_shape not in answers:
                answers.append(wrong_shape)
        
        # 打乱答案顺序
        random.shuffle(answers)
        
        # 设置按钮文本
        for i in range(3):
            self.answer_buttons[i].setText(answers[i])
            self.answer_buttons[i].setEnabled(True)
        
        # 保存问题数据
        self.current_num1 = 0
        self.current_num2 = 0
        self.current_operation = "形状"
        self.current_shape = shape_emoji
    
    def generate_number_matching_question(self):
        """生成数字匹配问题"""
        # 生成1-10之间的随机数字
        self.correct_answer = random.randint(1, 10)
        
        # 显示问题
        dots = "● " * self.correct_answer
        self.question_label.setText(f"请选择对应的数字: {dots}")
        
        # 生成答案选项
        answers = [self.correct_answer]
        while len(answers) < 3:
            wrong_answer = random.randint(1, 10)
            if wrong_answer not in answers:
                answers.append(wrong_answer)
        
        # 打乱答案顺序
        random.shuffle(answers)
        
        # 设置按钮文本
        for i in range(3):
            self.answer_buttons[i].setText(str(answers[i]))
            self.answer_buttons[i].setEnabled(True)
        
        # 保存问题数据
        self.current_num1 = self.correct_answer
        self.current_num2 = 0
        self.current_operation = "匹配"
    
    def generate_arithmetic_question(self, max_num):
        """生成算术问题"""
        # 随机选择运算类型
        operation = random.choice(["+", "-"])
        
        if operation == "+":
            # 加法
            num1 = random.randint(1, max_num)
            num2 = random.randint(1, max_num - num1)
            self.correct_answer = num1 + num2
        else:
            # 减法，确保结果为正数
            num1 = random.randint(1, max_num)
            num2 = random.randint(1, num1)
            self.correct_answer = num1 - num2
        
        # 显示问题
        self.question_label.setText(f"{num1} {operation} {num2} = ?")
        
        # 生成答案选项
        answers = [self.correct_answer]
        while len(answers) < 3:
            wrong_answer = self.correct_answer + random.randint(-5, 5)
            if wrong_answer not in answers and wrong_answer >= 0:
                answers.append(wrong_answer)
        
        # 打乱答案顺序
        random.shuffle(answers)
        
        # 设置按钮文本
        for i in range(3):
            self.answer_buttons[i].setText(str(answers[i]))
            self.answer_buttons[i].setEnabled(True)
        
        # 保存问题数据
        self.current_num1 = num1
        self.current_num2 = num2
        self.current_operation = operation
    
    def check_answer(self):
        button = self.sender()
        selected_text = button.text()
        
        # 根据游戏模式处理答案
        if self.current_mode in ["数字识别", "数字匹配", "10以内加减法", "20以内加减法"]:
            selected_answer = int(selected_text)
            is_correct = selected_answer == self.correct_answer
        elif self.current_mode == "形状认知":
            selected_answer = selected_text
            is_correct = selected_answer == self.correct_answer
        else:
            selected_answer = int(selected_text)
            is_correct = selected_answer == self.correct_answer
        
        # 更新家长监控数据
        self.parent_data["total_answers"] += 1
        if is_correct:
            self.parent_data["correct_answers"] += 1
        
        if is_correct:
            # 正确答案
            self.score += 10
            self.question_count += 1
            
            # 显示正确反馈
            self.feedback_label.setText("🎉 太棒了！")
            self.feedback_label.setStyleSheet("color: #ff6b6b;")
            self.feedback_label.show()
            
            # 更新等级
            if self.question_count % 5 == 0:
                self.level += 1
                # 显示升级反馈
                self.feedback_label.setText("🌟 升级啦！")
                self.feedback_label.setStyleSheet("color: #feca57;")
        else:
            # 错误答案
            self.question_count += 1
            
            # 显示错误反馈
            self.feedback_label.setText("💪 再试一次！")
            self.feedback_label.setStyleSheet("color: #48dbfb;")
            self.feedback_label.show()
        
        # 3秒后隐藏反馈
        QTimer.singleShot(2000, self.feedback_label.hide)
        
        # 更新分数
        self.score_label.setText(f"得分: {self.score}  等级: {self.level}")
        
        # 更新游戏进度
        self.update_progress()
        
        # 生成新问题
        QTimer.singleShot(2000, self.generate_question)
    
    def start_animation(self):
        """开始动画"""
        self.animation_step = 0
        self.animation_timer.start(self.animation_speed)  # 根据游戏模式调整动画速度
    
    def update_animation(self):
        """更新动画步骤"""
        self.animation_step += 1
        
        # 根据游戏模式执行不同的动画
        if self.current_mode in ["10以内加减法", "20以内加减法"]:
            # 算术动画
            self.play_arithmetic_animation()
        elif self.current_mode == "数字识别":
            # 数字识别动画
            self.play_number_recognition_animation()
        elif self.current_mode == "形状认知":
            # 形状认知动画
            self.play_shape_recognition_animation()
        elif self.current_mode == "数字匹配":
            # 数字匹配动画
            self.play_number_matching_animation()
        else:
            # 默认算术动画
            self.play_arithmetic_animation()
    
    def play_arithmetic_animation(self):
        """播放算术动画"""
        colors = ["🔴", "🟡", "🟢", "🔵", "🟣", "🟠"]
        
        if self.current_operation == "+" and self.animation_step <= 3:
            # 加法动画
            if self.animation_step == 1:
                # 显示第一个数 - 彩色圆点
                dots1 = " ".join([colors[i % len(colors)] for i in range(self.current_num1)])
                self.animation_label.setText(f"<font size='6'>{dots1}</font>")
            elif self.animation_step == 2:
                # 显示加号和第二个数 - 彩色圆点
                dots1 = " ".join([colors[i % len(colors)] for i in range(self.current_num1)])
                dots2 = " ".join([colors[i % len(colors)] for i in range(self.current_num2)])
                self.animation_label.setText(f"<font size='6'>{dots1} + {dots2} = ?</font>")
            else:
                # 显示结果 - 彩色圆点
                dots1 = " ".join([colors[i % len(colors)] for i in range(self.current_num1)])
                dots2 = " ".join([colors[i % len(colors)] for i in range(self.current_num2)])
                result_dots = " ".join([colors[i % len(colors)] for i in range(self.correct_answer)])
                self.animation_label.setText(f"<font size='6'>{dots1} + {dots2} = {result_dots}</font>")
                self.animation_timer.stop()
        
        elif self.current_operation == "-" and self.animation_step <= 3:
            # 减法动画
            if self.animation_step == 1:
                # 显示第一个数 - 彩色圆点
                dots1 = " ".join([colors[i % len(colors)] for i in range(self.current_num1)])
                self.animation_label.setText(f"<font size='6'>{dots1}</font>")
            elif self.animation_step == 2:
                # 显示减号和第二个数 - 彩色圆点
                dots1 = " ".join([colors[i % len(colors)] for i in range(self.current_num1)])
                dots2 = " ".join([colors[i % len(colors)] for i in range(self.current_num2)])
                self.animation_label.setText(f"<font size='6'>{dots1} - {dots2} = ?</font>")
            else:
                # 显示结果 - 彩色圆点和叉号
                dots1 = []
                for i in range(self.current_num1):
                    if i < self.current_num2:
                        dots1.append("❌")
                    else:
                        dots1.append(colors[i % len(colors)])
                crossed_dots = " ".join(dots1)
                remaining_dots = " ".join([colors[i % len(colors)] for i in range(self.correct_answer)])
                self.animation_label.setText(f"<font size='6'>{crossed_dots} = {remaining_dots}</font>")
                self.animation_timer.stop()
        
        else:
            # 动画结束
            self.animation_timer.stop()
    
    def play_number_recognition_animation(self):
        """播放数字识别动画"""
        colors = ["🔴", "🟡", "🟢", "🔵", "🟣", "🟠"]
        
        if self.animation_step <= 2:
            if self.animation_step == 1:
                # 显示数字和对应的圆点
                dots = " ".join([colors[i % len(colors)] for i in range(self.current_num1)])
                self.animation_label.setText(f"<font size='6'>数字: {self.current_num1}<br>{dots}</font>")
            else:
                # 显示答案
                dots = " ".join([colors[i % len(colors)] for i in range(self.current_num1)])
                self.animation_label.setText(f"<font size='6'>数字: {self.current_num1}<br>{dots}<br>答案: {self.correct_answer}</font>")
                self.animation_timer.stop()
        else:
            self.animation_timer.stop()
    
    def play_shape_recognition_animation(self):
        """播放形状认知动画"""
        if self.animation_step <= 2:
            if self.animation_step == 1:
                # 显示形状
                self.animation_label.setText(f"<font size='12'>{self.current_shape}</font>")
            else:
                # 显示形状名称
                self.animation_label.setText(f"<font size='12'>{self.current_shape}<br>形状: {self.correct_answer}</font>")
                self.animation_timer.stop()
        else:
            self.animation_timer.stop()
    
    def play_number_matching_animation(self):
        """播放数字匹配动画"""
        colors = ["🔴", "🟡", "🟢", "🔵", "🟣", "🟠"]
        
        if self.animation_step <= 2:
            if self.animation_step == 1:
                # 显示圆点
                dots = " ".join([colors[i % len(colors)] for i in range(self.current_num1)])
                self.animation_label.setText(f"<font size='6'>{dots}</font>")
            else:
                # 显示对应的数字
                dots = " ".join([colors[i % len(colors)] for i in range(self.current_num1)])
                self.animation_label.setText(f"<font size='6'>{dots}<br>对应的数字: {self.correct_answer}</font>")
                self.animation_timer.stop()
        else:
            self.animation_timer.stop()
    
    def reset_game(self):
        """重置游戏数据"""
        # 重置游戏数据
        self.score = 0
        self.level = 1
        self.question_count = 0
        self.game_progress = 0
        self.start_time = time.time()
        
        # 更新UI
        self.score_label.setText(f"得分: {self.score}  等级: {self.level}")
        self.progress_bar.setValue(0)
        self.duration_label.setText("游戏时长: 00:00")
        self.feedback_label.hide()
        
        # 重置家长监控数据
        self.parent_data = {
            "start_time": time.strftime("%Y-%m-%d %H:%M:%S"),
            "game_mode": [],
            "correct_answers": 0,
            "total_answers": 0,
            "duration": 0
        }

if __name__ == "__main__":
    app = QApplication(sys.argv)
    game = MathGame()
    game.show()
    sys.exit(app.exec_())
