from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *
from PyQt6.QtSvgWidgets import QSvgWidget
import sys
import json
import os
from datetime import datetime
import math
import random

class ModernTreeWidget(QWidget):
    """ويدجت مخصص لرسم شجرة واقعية"""
    
    leafClicked = pyqtSignal(str, dict)  # إشارة عند النقر على ورقة
    leafHovered = pyqtSignal(str, dict)  # إشارة عند التحويم
    
    def __init__(self):
        super().__init__()
        self.categories = {}
        self.hovered_leaf = None
        self.setMinimumSize(800, 600)
        self.setMouseTracking(True)
        self.leaves_data = []  # لتخزين مواقع الأوراق
        
    def set_categories(self, categories):
        self.categories = categories
        self.update()
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        
        width = self.width()
        height = self.height()
        
        self.leaves_data = []
        
        # خلفية سماء متدرجة
        sky_gradient = QLinearGradient(0, 0, 0, height)
        sky_gradient.setColorAt(0, QColor(135, 206, 250))
        sky_gradient.setColorAt(0.5, QColor(176, 224, 230))
        sky_gradient.setColorAt(1, QColor(152, 216, 200))
        painter.fillRect(0, 0, width, height, sky_gradient)
        
        # شمس مشعة
        self.draw_sun(painter, width - 100, 80)
        
        # سحب
        self.draw_clouds(painter, width, height)
        
        # جبال خلفية
        self.draw_mountains(painter, width, height)
        
        # أرض عشبية
        grass_height = 150
        grass_y = height - grass_height
        
        grass_gradient = QLinearGradient(0, grass_y, 0, height)
        grass_gradient.setColorAt(0, QColor(46, 204, 113))
        grass_gradient.setColorAt(0.5, QColor(39, 174, 96))
        grass_gradient.setColorAt(1, QColor(34, 153, 84))
        painter.fillRect(0, grass_y, width, grass_height, grass_gradient)
        
        # حشائش صغيرة
        self.draw_grass(painter, width, grass_y, height)
        
        # ظل الشجرة
        shadow = QRadialGradient(width/2, grass_y + 20, 120)
        shadow.setColorAt(0, QColor(0, 0, 0, 60))
        shadow.setColorAt(1, QColor(0, 0, 0, 0))
        painter.setBrush(shadow)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(QPointF(width/2, grass_y + 20), 120, 40)
        
        # جذع الشجرة
        trunk_x = width / 2
        trunk_y = grass_y
        trunk_height = 250
        
        self.draw_trunk(painter, trunk_x, trunk_y, trunk_height)
        
        # الأفرع والأوراق
        self.draw_branches_and_leaves(painter, trunk_x, trunk_y - trunk_height)
        
        # عنوان جميل مع تأثير
        self.draw_title(painter, width)
        
    def draw_sun(self, painter, x, y):
        """رسم شمس مشعة واقعية"""
        # توهج الشمس
        for i in range(50, 0, -5):
            alpha = int(100 - i * 2)
            color = QColor(255, 250 - i, 100 + i, alpha)
            painter.setBrush(color)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawEllipse(QPointF(x, y), i, i)
        
        # الشمس نفسها
        sun_gradient = QRadialGradient(x, y, 30)
        sun_gradient.setColorAt(0, QColor(255, 255, 200))
        sun_gradient.setColorAt(0.7, QColor(255, 230, 109))
        sun_gradient.setColorAt(1, QColor(255, 200, 50))
        painter.setBrush(sun_gradient)
        painter.drawEllipse(QPointF(x, y), 30, 30)
        
        # أشعة الشمس
        painter.setPen(QPen(QColor(255, 230, 109, 150), 3, Qt.PenStyle.SolidLine))
        for angle in range(0, 360, 45):
            rad = math.radians(angle)
            x1 = x + 40 * math.cos(rad)
            y1 = y + 40 * math.sin(rad)
            x2 = x + 60 * math.cos(rad)
            y2 = y + 60 * math.sin(rad)
            painter.drawLine(QPointF(x1, y1), QPointF(x2, y2))
    
    def draw_clouds(self, painter, width, height):
        """رسم سحب واقعية"""
        clouds_positions = [(150, 100, 80), (width - 200, 120, 70), (width/2, 80, 90)]
        
        for cx, cy, size in clouds_positions:
            painter.setPen(Qt.PenStyle.NoPen)
            # ظل السحابة
            painter.setBrush(QColor(200, 200, 200, 50))
            painter.drawEllipse(QPointF(cx + 5, cy + 5), size, size * 0.6)
            
            # السحابة
            cloud_gradient = QRadialGradient(cx, cy, size)
            cloud_gradient.setColorAt(0, QColor(255, 255, 255, 220))
            cloud_gradient.setColorAt(1, QColor(240, 240, 240, 150))
            painter.setBrush(cloud_gradient)
            
            painter.drawEllipse(QPointF(cx, cy), size, size * 0.6)
            painter.drawEllipse(QPointF(cx - size * 0.5, cy), size * 0.7, size * 0.5)
            painter.drawEllipse(QPointF(cx + size * 0.5, cy), size * 0.7, size * 0.5)
            painter.drawEllipse(QPointF(cx, cy - size * 0.3), size * 0.6, size * 0.5)
    
    def draw_mountains(self, painter, width, height):
        """رسم جبال في الخلفية"""
        grass_y = height - 150
        
        # جبل خلفي
        mountain1 = QPolygonF([
            QPointF(0, grass_y),
            QPointF(width * 0.3, grass_y - 150),
            QPointF(width * 0.6, grass_y)
        ])
        painter.setBrush(QColor(100, 149, 237, 100))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawPolygon(mountain1)
        
        # جبل أمامي
        mountain2 = QPolygonF([
            QPointF(width * 0.4, grass_y),
            QPointF(width * 0.7, grass_y - 120),
            QPointF(width, grass_y)
        ])
        painter.setBrush(QColor(119, 136, 153, 120))
        painter.drawPolygon(mountain2)
    
    def draw_grass(self, painter, width, grass_y, height):
        """رسم حشائش صغيرة"""
        painter.setPen(QPen(QColor(30, 126, 52), 2, Qt.PenStyle.SolidLine))
        
        for _ in range(50):
            gx = random.randint(0, width)
            gy = grass_y + random.randint(0, 60)
            gh = random.randint(10, 25)
            bend = random.randint(-8, 8)
            
            painter.drawLine(QPointF(gx, gy), QPointF(gx + bend, gy - gh))
    
    def draw_trunk(self, painter, x, y, height):
        """رسم جذع واقعي بتأثير ثلاثي الأبعاد"""
        trunk_width = 50
        
        # تدرج الجذع
        trunk_gradient = QLinearGradient(x - trunk_width/2, 0, x + trunk_width/2, 0)
        trunk_gradient.setColorAt(0, QColor(79, 57, 45))
        trunk_gradient.setColorAt(0.3, QColor(139, 105, 85))
        trunk_gradient.setColorAt(0.7, QColor(101, 67, 33))
        trunk_gradient.setColorAt(1, QColor(69, 47, 35))
        
        # الجذع الرئيسي
        trunk_path = QPainterPath()
        trunk_path.moveTo(x - trunk_width/2, y)
        trunk_path.cubicTo(
            x - trunk_width/2 - 5, y - height/3,
            x - trunk_width/2 + 5, y - height * 2/3,
            x - trunk_width/3, y - height
        )
        trunk_path.lineTo(x + trunk_width/3, y - height)
        trunk_path.cubicTo(
            x + trunk_width/2 + 5, y - height * 2/3,
            x + trunk_width/2 - 5, y - height/3,
            x + trunk_width/2, y
        )
        trunk_path.closeSubpath()
        
        painter.setBrush(trunk_gradient)
        painter.setPen(QPen(QColor(50, 30, 20), 2))
        painter.drawPath(trunk_path)
        
        # نسيج الجذع (خطوط)
        painter.setPen(QPen(QColor(60, 40, 25, 150), 1))
        for i in range(15):
            y_pos = y - random.randint(20, int(height - 20))
            x_offset = random.randint(-5, 5)
            painter.drawLine(
                QPointF(x - trunk_width/2 + x_offset, y_pos),
                QPointF(x + trunk_width/2 + x_offset, y_pos)
            )
        
        # تفاصيل الجذع (عقد)
        painter.setBrush(QColor(90, 60, 40))
        painter.setPen(Qt.PenStyle.NoPen)
        for _ in range(5):
            knot_x = x + random.randint(-15, 15)
            knot_y = y - random.randint(30, int(height - 30))
            painter.drawEllipse(QPointF(knot_x, knot_y), 8, 12)
    
    def draw_branches_and_leaves(self, painter, start_x, start_y):
        """رسم الأفرع والأوراق"""
        if not self.categories:
            return
        
        categories_list = list(self.categories.items())
        num_categories = len(categories_list)
        
        for i, (cat_name, cat_info) in enumerate(categories_list):
            # توزيع الأفرع
            angle = -90 + (i - num_categories/2) * (140 / max(num_categories, 1))
            
            self.draw_branch_recursive(
                painter, start_x, start_y, angle, 
                cat_name, cat_info, depth=0, max_depth=2
            )
    
    def draw_branch_recursive(self, painter, x, y, angle, cat_name, cat_info, depth, max_depth):
        """رسم فرع بشكل تكراري"""
        if depth > max_depth:
            return
        
        achievements = cat_info["achievements"]
        branch_length = 120 - depth * 40 + min(len(achievements) * 8, 60)
        branch_width = 15 - depth * 5
        
        rad = math.radians(angle)
        end_x = x + branch_length * math.cos(rad)
        end_y = y + branch_length * math.sin(rad)
        
        # رسم الفرع بتدرج
        branch_gradient = QLinearGradient(x, y, end_x, end_y)
        branch_gradient.setColorAt(0, QColor(101, 67, 33))
        branch_gradient.setColorAt(1, QColor(139, 105, 85))
        
        painter.setPen(QPen(branch_gradient, branch_width, Qt.PenStyle.SolidLine, 
                          Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        painter.drawLine(QPointF(x, y), QPointF(end_x, end_y))
        
        # رسم الأوراق
        if len(achievements) > 0:
            for i, achievement in enumerate(achievements):
                leaf_progress = (i + 1) / len(achievements)
                leaf_distance = branch_length * 0.8 * leaf_progress
                
                leaf_angle = angle + random.randint(-40, 40)
                leaf_rad = math.radians(leaf_angle)
                
                leaf_x = x + leaf_distance * math.cos(rad) + random.randint(-20, 20)
                leaf_y = y + leaf_distance * math.sin(rad) + random.randint(-15, 15)
                
                self.draw_leaf(painter, leaf_x, leaf_y, cat_info["color"], 
                             cat_name, achievement, depth)
        else:
            # برعم إذا لم توجد إنجازات
            painter.setBrush(QColor(139, 69, 19))
            painter.setPen(QPen(QColor(101, 67, 33), 2))
            painter.drawEllipse(QPointF(end_x, end_y), 6, 8)
        
        # أفرع فرعية
        if depth < max_depth and len(achievements) > 2:
            sub_angles = [angle - 40, angle + 40]
            for sub_angle in sub_angles:
                self.draw_branch_recursive(
                    painter, end_x, end_y, sub_angle,
                    cat_name, cat_info, depth + 1, max_depth
                )
    
    def draw_leaf(self, painter, x, y, color_hex, cat_name, achievement, depth):
        """رسم ورقة واقعية"""
        size = 12 + depth * 2
        qcolor = QColor(color_hex)
        
        # حفظ بيانات الورقة للتفاعل
        self.leaves_data.append({
            'x': x, 'y': y, 'size': size,
            'category': cat_name, 'achievement': achievement,
            'color': color_hex
        })
        
        # ظل الورقة
        shadow_path = QPainterPath()
        shadow_path.moveTo(x + 2, y - size + 2)
        shadow_path.cubicTo(x + size + 2, y - size/3 + 2, x + size + 2, y + size/3 + 2, x + 2, y + size + 2)
        shadow_path.cubicTo(x - size + 2, y + size/3 + 2, x - size + 2, y - size/3 + 2, x + 2, y - size + 2)
        
        painter.setBrush(QColor(0, 0, 0, 40))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawPath(shadow_path)
        
        # الورقة الرئيسية
        leaf_path = QPainterPath()
        leaf_path.moveTo(x, y - size)
        leaf_path.cubicTo(x + size, y - size/3, x + size, y + size/3, x, y + size)
        leaf_path.cubicTo(x - size, y + size/3, x - size, y - size/3, x, y - size)
        
        # تدرج الورقة
        leaf_gradient = QRadialGradient(x - size/3, y - size/3, size)
        leaf_gradient.setColorAt(0, qcolor.lighter(130))
        leaf_gradient.setColorAt(0.7, qcolor)
        leaf_gradient.setColorAt(1, qcolor.darker(120))
        
        painter.setBrush(leaf_gradient)
        
        # تحديد لون الحافة بناءً على التحويم
        is_hovered = self.hovered_leaf and \
                    self.hovered_leaf['category'] == cat_name and \
                    self.hovered_leaf['achievement'] == achievement
        
        if is_hovered:
            painter.setPen(QPen(QColor(255, 255, 255), 3))
        else:
            painter.setPen(QPen(qcolor.darker(150), 2))
        
        painter.drawPath(leaf_path)
        
        # عرق الورقة
        painter.setPen(QPen(qcolor.darker(140), 1.5))
        painter.drawLine(QPointF(x, y - size * 0.8), QPointF(x, y + size * 0.8))
        
        # عروق فرعية
        painter.setPen(QPen(qcolor.darker(130), 1))
        for i in range(-3, 4):
            if i == 0:
                continue
            vein_y = y + i * size / 4
            vein_length = size * 0.4 * (1 - abs(i) / 4)
            painter.drawLine(QPointF(x, vein_y), QPointF(x - vein_length, vein_y - 2))
            painter.drawLine(QPointF(x, vein_y), QPointF(x + vein_length, vein_y - 2))
        
        # لمعة على الورقة
        painter.setBrush(QColor(255, 255, 255, 100))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(QPointF(x - size/3, y - size/2), size/4, size/5)
    
    def draw_title(self, painter, width):
        """رسم عنوان جميل"""
        # تم إزالة اللافتة من فوق الشجرة
        pass
    
    def mouseMoveEvent(self, event):
        """التعامل مع حركة الماوس"""
        pos = event.pos()
        found_leaf = None
        
        for leaf in self.leaves_data:
            distance = math.sqrt((pos.x() - leaf['x'])**2 + (pos.y() - leaf['y'])**2)
            if distance < leaf['size'] * 1.2:
                found_leaf = leaf
                break
        
        if found_leaf != self.hovered_leaf:
            self.hovered_leaf = found_leaf
            self.update()
            
            if found_leaf:
                self.setCursor(Qt.CursorShape.PointingHandCursor)
                self.leafHovered.emit(found_leaf['category'], found_leaf['achievement'])
            else:
                self.setCursor(Qt.CursorShape.ArrowCursor)
    
    def mousePressEvent(self, event):
        """التعامل مع النقر"""
        if self.hovered_leaf and event.button() == Qt.MouseButton.LeftButton:
            self.leafClicked.emit(
                self.hovered_leaf['category'],
                self.hovered_leaf['achievement']
            )


class StatsWidget(QWidget):
    """ويدجت الإحصائيات الدائرية"""
    
    def __init__(self):
        super().__init__()
        self.categories = {}
        self.setMinimumHeight(300)
        
    def set_categories(self, categories):
        self.categories = categories
        self.update()
    
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        width = self.width()
        height = self.height()
        
        total = sum(len(cat["achievements"]) for cat in self.categories.values())
        
        # عنوان
        painter.setPen(QColor(44, 62, 80))
        font = QFont('Arial', 15, QFont.Weight.Bold)
        painter.setFont(font)
        painter.drawText(0, 0, width, 45, Qt.AlignmentFlag.AlignCenter, 
                        f"إجمالي الإنجازات: {total} 🌟")
        
        if total == 0:
            painter.setPen(QColor(127, 140, 141))
            painter.setFont(QFont('Arial', 12))
            painter.drawText(0, 50, width, height - 50, 
                           Qt.AlignmentFlag.AlignCenter, 
                           "لا توجد إنجازات بعد\nابدأ رحلتك الآن! 🚀")
            return
        
        # رسم مخطط دائري
        center_x, center_y = width / 2, height / 2 + 30
        radius = min(width, height) / 4.5
        
        start_angle = 0
        
        for cat_name, cat_info in self.categories.items():
            count = len(cat_info["achievements"])
            if count == 0:
                continue
            
            span_angle = (count / total) * 360
            
            # تأثير ثلاثي الأبعاد
            for i in range(5):
                rect = QRectF(center_x - radius + i, center_y - radius + i,
                            radius * 2 - i * 2, radius * 2 - i * 2)
                
                color = QColor(cat_info["color"]).darker(110 + i * 10)
                painter.setBrush(color)
                painter.setPen(Qt.PenStyle.NoPen)
                painter.drawPie(rect, int(start_angle * 16), int(span_angle * 16))
            
            # القطاع الرئيسي
            rect = QRectF(center_x - radius, center_y - radius,
                         radius * 2, radius * 2)
            
            painter.setBrush(QColor(cat_info["color"]))
            painter.setPen(QPen(Qt.GlobalColor.white, 3))
            painter.drawPie(rect, int(start_angle * 16), int(span_angle * 16))
            
            # النسبة
            mid_angle = start_angle + span_angle / 2
            label_radius = radius * 0.65
            label_x = center_x + label_radius * math.cos(math.radians(mid_angle))
            label_y = center_y + label_radius * math.sin(math.radians(mid_angle))
            
            percentage = (count / total) * 100
            painter.setPen(Qt.GlobalColor.white)
            painter.setFont(QFont('Arial', 11, QFont.Weight.Bold))
            painter.drawText(QRectF(label_x - 30, label_y - 15, 60, 30),
                           Qt.AlignmentFlag.AlignCenter, f"{percentage:.0f}%")
            
            start_angle += span_angle
        
        # وسيلة إيضاح
        legend_y = height - 110
        col = 0
        row = 0
        
        for cat_name, cat_info in self.categories.items():
            count = len(cat_info["achievements"])
            if count == 0:
                continue
            
            x_pos = 20 + col * (width / 2)
            y_pos = legend_y + row * 28
            
            painter.setBrush(QColor(cat_info["color"]))
            painter.setPen(QPen(QColor(189, 195, 199), 2))
            painter.drawRect(int(x_pos), int(y_pos), 18, 18)
            
            painter.setPen(QColor(44, 62, 80))
            painter.setFont(QFont('Arial', 11))
            painter.drawText(int(x_pos + 28), int(y_pos + 14),
                           f"{cat_info['icon']} {cat_name}: {count}")
            
            col += 1
            if col >= 2:
                col = 0
                row += 1


class GrowthTreeApp(QMainWindow):
    """النافذة الرئيسية للتطبيق"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🌱 خريطة النمو الشخصي - شجرة التطور")
        self.setGeometry(100, 100, 1600, 900)
        
        # الألوان الحديثة المحسّنة
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f7fa;
            }
            QWidget {
                color: #2c3e50;
                font-family: Arial;
            }
            QLabel {
                color: #2c3e50;
            }
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                padding: 12px 24px;
                font-size: 14px;
                font-weight: bold;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #1f5f8b;
            }
            QTextEdit, QLineEdit, QComboBox {
                background-color: white;
                color: #2c3e50;
                border: 2px solid #bdc3c7;
                padding: 10px;
                border-radius: 6px;
                font-size: 13px;
            }
            QTextEdit:focus, QLineEdit:focus, QComboBox:focus {
                border: 2px solid #3498db;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid #2c3e50;
            }
            QScrollBar:vertical {
                background-color: #ecf0f1;
                width: 12px;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical {
                background-color: #95a5a6;
                border-radius: 6px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #3498db;
            }
            QGroupBox {
                background-color: white;
                border: 2px solid #e0e6ed;
                border-radius: 12px;
                margin-top: 10px;
                padding-top: 20px;
                font-weight: bold;
                font-size: 15px;
            }
            QGroupBox::title {
                color: #3498db;
                subcontrol-origin: margin;
                left: 15px;
                padding: 5px 10px;
            }
        """)
        
        # البيانات
        self.categories = {
            "تعلم": {"color": "#3498db", "icon": "📚", "achievements": []},
            "صحة": {"color": "#2ecc71", "icon": "💪", "achievements": []},
            "هواية": {"color": "#e74c3c", "icon": "🎨", "achievements": []},
            "عمل": {"color": "#9b59b6", "icon": "💼", "achievements": []},
            "علاقات": {"color": "#f39c12", "icon": "👥", "achievements": []}
        }
        
        self.load_data()
        self.init_ui()
        
    def init_ui(self):
        """إنشاء الواجهة"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # الشريط الجانبي
        sidebar = self.create_sidebar()
        main_layout.addWidget(sidebar)
        
        # منطقة الشجرة
        tree_container = QWidget()
        tree_container.setStyleSheet("background-color: #f5f7fa;")
        tree_layout = QVBoxLayout(tree_container)
        tree_layout.setContentsMargins(20, 20, 20, 20)
        
        self.tree_widget = ModernTreeWidget()
        self.tree_widget.set_categories(self.categories)
        self.tree_widget.leafClicked.connect(self.show_achievement_dialog)
        self.tree_widget.leafHovered.connect(self.update_status)
        tree_layout.addWidget(self.tree_widget)
        
        # شريط الحالة
        self.status_label = QLabel("جاهز للبدء... 🚀")
        self.status_label.setStyleSheet("""
            background-color: #ecf0f1;
            color: #34495e;
            padding: 12px 20px;
            font-size: 12px;
            border-radius: 6px;
            font-weight: bold;
        """)
        tree_layout.addWidget(self.status_label)
        
        main_layout.addWidget(tree_container, stretch=1)
        
    def create_sidebar(self):
        """إنشاء الشريط الجانبي"""
        sidebar = QWidget()
        sidebar.setFixedWidth(420)
        sidebar.setStyleSheet("background-color: #ecf0f1;")
        
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # العنوان
        header = QWidget()
        header.setFixedHeight(100)
        header.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #3498db, stop:1 #2980b9);
        """)
        header_layout = QVBoxLayout(header)
        
        icon_label = QLabel("🌳")
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        icon_label.setStyleSheet("font-size: 36px; background: transparent;")
        header_layout.addWidget(icon_label)
        
        title_label = QLabel("شجرة النمو الشخصي")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("""
            font-size: 17px;
            font-weight: bold;
            color: white;
            background: transparent;
        """)
        header_layout.addWidget(title_label)
        
        layout.addWidget(header)
        
        # منطقة قابلة للتمرير
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setStyleSheet("background-color: #ecf0f1; border: none;")
        
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setSpacing(20)
        scroll_layout.setContentsMargins(15, 20, 15, 20)
        
        # بطاقة إضافة إنجاز
        add_group = QGroupBox("")
        add_layout = QVBoxLayout(add_group)
        add_layout.setSpacing(15)
        
        label1 = QLabel("المجال:")
        label1.setStyleSheet("font-weight: bold; font-size: 13px; color: #34495e;")
        add_layout.addWidget(label1)
        
        self.category_combo = QComboBox()
        self.category_combo.addItems(list(self.categories.keys()))
        self.category_combo.setMinimumHeight(45)
        add_layout.addWidget(self.category_combo)
        
        label2 = QLabel("وصف الإنجاز:")
        label2.setStyleSheet("font-weight: bold; font-size: 13px; color: #34495e;")
        add_layout.addWidget(label2)
        
        self.achievement_text = QTextEdit()
        self.achievement_text.setPlaceholderText("اكتب إنجازك هنا...")
        self.achievement_text.setMinimumHeight(100)
        self.achievement_text.setMaximumHeight(120)
        add_layout.addWidget(self.achievement_text)
        
        add_btn = QPushButton("إضافة الإنجاز ✨")
        add_btn.setMinimumHeight(50)
        add_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        add_btn.clicked.connect(self.add_achievement)
        add_layout.addWidget(add_btn)
        
        scroll_layout.addWidget(add_group)
        
        # بطاقة الإحصائيات
        stats_group = QGroupBox("📊 الإحصائيات")
        stats_layout = QVBoxLayout(stats_group)
        
        self.stats_widget = StatsWidget()
        self.stats_widget.set_categories(self.categories)
        self.stats_widget.setMinimumHeight(320)
        stats_layout.addWidget(self.stats_widget)
        
        scroll_layout.addWidget(stats_group)
        
        # بطاقة إضافة مجال
        category_group = QGroupBox("⚙️ إضافة مجال جديد")
        category_layout = QVBoxLayout(category_group)
        category_layout.setSpacing(15)
        
        label3 = QLabel("اسم المجال:")
        label3.setStyleSheet("font-weight: bold; font-size: 13px; color: #34495e;")
        category_layout.addWidget(label3)
        
        self.new_category_input = QLineEdit()
        self.new_category_input.setPlaceholderText("مثال: رياضة، قراءة...")
        self.new_category_input.setMinimumHeight(45)
        category_layout.addWidget(self.new_category_input)
        
        add_cat_btn = QPushButton("إضافة المجال 🆕")
        add_cat_btn.setMinimumHeight(50)
        add_cat_btn.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
            }
            QPushButton:hover {
                background-color: #229954;
            }
            QPushButton:pressed {
                background-color: #1e8449;
            }
        """)
        add_cat_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        add_cat_btn.clicked.connect(self.add_category)
        category_layout.addWidget(add_cat_btn)
        
        scroll_layout.addWidget(category_group)
        scroll_layout.addStretch()
        
        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)
        
        return sidebar
    
    def add_achievement(self):
        """إضافة إنجاز جديد"""
        category = self.category_combo.currentText()
        text = self.achievement_text.toPlainText().strip()
        
        if not text:
            QMessageBox.warning(self, "تحذير", "يرجى إدخال وصف الإنجاز!")
            return
        
        achievement = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "text": text
        }
        
        self.categories[category]["achievements"].append(achievement)
        self.save_data()
        self.achievement_text.clear()
        
        # تحديث الواجهة
        self.tree_widget.set_categories(self.categories)
        self.stats_widget.set_categories(self.categories)
        
        # رسالة نجاح
        self.show_success_message(f"تم إضافة إنجاز في '{category}'")
        self.status_label.setText(f"✅ تم إضافة إنجاز جديد في {category}")
        
    def add_category(self):
        """إضافة مجال جديد"""
        new_category = self.new_category_input.text().strip()
        
        if not new_category:
            QMessageBox.warning(self, "تحذير", "يرجى إدخال اسم المجال!")
            return
        
        if new_category in self.categories:
            QMessageBox.warning(self, "تحذير", "هذا المجال موجود بالفعل!")
            return
        
        # ألوان ورموز متنوعة
        colors_icons = [
            {"color": "#1abc9c", "icon": "🌿"},
            {"color": "#d35400", "icon": "🚀"},
            {"color": "#c0392b", "icon": "❤️"},
            {"color": "#16a085", "icon": "📊"},
            {"color": "#8e44ad", "icon": "🎯"},
            {"color": "#e67e22", "icon": "⚡"},
            {"color": "#27ae60", "icon": "🎵"}
        ]
        
        color_index = len(self.categories) % len(colors_icons)
        
        self.categories[new_category] = {
            "color": colors_icons[color_index]["color"],
            "icon": colors_icons[color_index]["icon"],
            "achievements": []
        }
        
        # تحديث القائمة
        self.category_combo.clear()
        self.category_combo.addItems(list(self.categories.keys()))
        self.category_combo.setCurrentText(new_category)
        
        self.new_category_input.clear()
        self.save_data()
        
        # تحديث الواجهة
        self.tree_widget.set_categories(self.categories)
        self.stats_widget.set_categories(self.categories)
        
        self.show_success_message(f"تم إضافة مجال '{new_category}'")
        
    def show_achievement_dialog(self, category, achievement):
        """عرض تفاصيل الإنجاز"""
        dialog = QDialog(self)
        dialog.setWindowTitle(f"إنجاز في {category}")
        dialog.setFixedSize(550, 400)
        dialog.setModal(True)
        
        dialog.setStyleSheet("""
            QDialog {
                background-color: #ecf0f1;
            }
            QLabel {
                color: #2c3e50;
            }
        """)
        
        layout = QVBoxLayout(dialog)
        layout.setSpacing(0)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # رأس الحوار
        header = QWidget()
        header.setFixedHeight(110)
        header.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #3498db, stop:1 #2980b9);
        """)
        header_layout = QVBoxLayout(header)
        
        title = QLabel(f"🏆 إنجاز في مجال {category}")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            font-size: 19px;
            font-weight: bold;
            color: white;
            background: transparent;
        """)
        header_layout.addWidget(title)
        
        layout.addWidget(header)
        
        # المحتوى
        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(35, 25, 35, 25)
        content_layout.setSpacing(18)
        
        date_label = QLabel("📅 التاريخ:")
        date_label.setStyleSheet("font-weight: bold; font-size: 14px; color: #2c3e50;")
        content_layout.addWidget(date_label)
        
        date_value = QLabel(achievement['date'])
        date_value.setStyleSheet("color: #7f8c8d; font-size: 13px; margin-left: 20px;")
        content_layout.addWidget(date_value)
        
        desc_label = QLabel("📝 الوصف:")
        desc_label.setStyleSheet("font-weight: bold; font-size: 14px; margin-top: 10px; color: #2c3e50;")
        content_layout.addWidget(desc_label)
        
        text_edit = QTextEdit()
        text_edit.setPlainText(achievement['text'])
        text_edit.setReadOnly(True)
        text_edit.setStyleSheet("""
            background-color: white;
            color: #2c3e50;
            border: 2px solid #bdc3c7;
            border-radius: 8px;
            padding: 15px;
            font-size: 13px;
        """)
        content_layout.addWidget(text_edit)
        
        # زر الإغلاق
        close_btn = QPushButton("إغلاق ✖")
        close_btn.setMinimumHeight(50)
        close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        close_btn.clicked.connect(dialog.close)
        content_layout.addWidget(close_btn)
        
        layout.addWidget(content)
        
        dialog.exec()
        
    def show_success_message(self, message):
        """عرض رسالة نجاح مع تأثير"""
        msg = QLabel(f"✨ {message} ✨", self)
        msg.setAlignment(Qt.AlignmentFlag.AlignCenter)
        msg.setStyleSheet("""
            background-color: #27ae60;
            color: white;
            font-size: 15px;
            font-weight: bold;
            padding: 18px 35px;
            border-radius: 10px;
        """)
        msg.setFixedSize(450, 70)
        
        # وضع الرسالة في الوسط
        msg.move(
            (self.width() - msg.width()) // 2,
            100
        )
        msg.show()
        
        # إخفاء الرسالة بعد 2 ثانية
        QTimer.singleShot(2000, msg.deleteLater)
    
    def update_status(self, category, achievement):
        """تحديث شريط الحالة"""
        text = achievement['text']
        if len(text) > 50:
            text = text[:50] + "..."
        self.status_label.setText(f"📌 {category}: {text}")
    
    def save_data(self):
        """حفظ البيانات"""
        try:
            with open("personal_growth_data.json", "w", encoding="utf-8") as f:
                json.dump(self.categories, f, ensure_ascii=False, indent=2)
        except Exception as e:
            QMessageBox.critical(self, "خطأ", f"تعذر حفظ البيانات: {e}")
    
    def load_data(self):
        """تحميل البيانات"""
        if os.path.exists("personal_growth_data.json"):
            try:
                with open("personal_growth_data.json", "r", encoding="utf-8") as f:
                    loaded_data = json.load(f)
                    for category, info in loaded_data.items():
                        if category in self.categories:
                            self.categories[category]["achievements"] = info.get("achievements", [])
                        else:
                            self.categories[category] = info
            except Exception as e:
                QMessageBox.critical(self, "خطأ", f"تعذر تحميل البيانات: {e}")


def main():
    """تشغيل التطبيق"""
    app = QApplication(sys.argv)
    
    # إعداد الخط العربي
    font = QFont("Arial", 10)
    app.setFont(font)
    
    # تعطيل معالجة DPI التلقائية لوضوح أفضل
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )
    
    window = GrowthTreeApp()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()