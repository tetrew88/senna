"""extra import"""
import ctypes
import math
import os
import re
import sys
import threading
import time
import traceback

"""graphic import"""
# Qt draws the windows: a computer without screen (example: a small server) can use senna without it
try:
    import PySide6
    from PySide6.QtCore import QBuffer, QByteArray, QEasingCurve, QEvent, QIODevice, QObject, QPoint, QPointF, QRectF, Qt, QThread, QTimer, QVariantAnimation, Signal
    from PySide6.QtGui import QColor, QConicalGradient, QFont, QFontDatabase, QFontMetricsF, QImage, QInputDevice, QKeyEvent, QLinearGradient, QMouseEvent, QPainter, QPen, QPixmap, QPointingDevice, QPolygonF, QRadialGradient, QRegion
    from PySide6.QtWidgets import QApplication, QFileDialog, QFrame, QLineEdit, QScrollArea, QScroller, QScrollerProperties, QWidget
    QT_IS_INSTALLED = True
except ImportError:
    QT_IS_INSTALLED = False

# the vector pictures (.svg) are in a separate part of Qt: without it, the windows work, only these pictures are not drawn
try:
    from PySide6.QtSvg import QSvgRenderer
    QT_SVG_IS_INSTALLED = True
except ImportError:
    QT_SVG_IS_INSTALLED = False

"""core imports"""
from globalValues import ARROW_DOWN
from globalValues import ARROW_LEFT
from globalValues import ARROW_RIGHT
from globalValues import ARROW_UP
from globalValues import ARROWS
from globalValues import BYTES_ENCODING
from globalValues import GRAPHIC_ALIGNMENTS
from globalValues import GRAPHIC_BLUR_MAX_STRENGTH
from globalValues import GRAPHIC_BLUR_STRENGTH
from globalValues import GRAPHIC_FAILURE_CODE
from globalValues import GRAPHIC_FULL_CIRCLE
from globalValues import GRAPHIC_GAUGE_ANGLE
from globalValues import GRAPHIC_SHADOW_OPACITY
from globalValues import GRAPHIC_TEXT_MAX_LENGTH
from globalValues import GRAPHIC_WINDOW_HEIGHT
from globalValues import GRAPHIC_WINDOW_WIDTH
from globalValues import MAX_GRAPHIC_SIZE
from globalValues import TOUCH_CANCEL
from globalValues import TOUCH_DRAG
from globalValues import TOUCH_LONG_PRESS
from globalValues import TOUCH_LONG_PRESS_DURATION
from globalValues import TOUCH_PRESS
from globalValues import TOUCH_RELEASE
from globalValues import WEB_PICTURE_QUALITY
from globalValues import WEB_SQUARE_SIZE
from globalValues import WINDOWS_ALL_PROGRAMS
from classes.tools.tool import *
from classes.tools.touchTools.touchTool import TouchTool

"""basic values"""
BASIC_DESCRIPTION = "instance of qt tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a qt tool"

if QT_IS_INSTALLED:
    class QtCaller(QObject):
        """
            messenger between the threads: Qt only accepts that the main thread changes a window
        """
        callAsked = Signal(object, tuple)

        def __init__(self):
            QObject.__init__(self)
            # queued: the method is executed later, by the thread which created the messenger
            self.callAsked.connect(self.call, Qt.ConnectionType.QueuedConnection)

        def call(self, method, values: tuple):
            QtTool.execute_method(method, *values)


    class QtDrawnWidget(QWidget):
        """
            widget drawn by a method of senna, created by create_widget and create_window of the QtTool
        """
        def __init__(self, parent=None, drawMethod=None, closeMethod=None, resizeMethod=None):
            QWidget.__init__(self, parent)
            self.drawMethod = drawMethod
            self.closeMethod = closeMethod
            self.resizeMethod = resizeMethod

        def paintEvent(self, event):
            if self.drawMethod is not None:
                painter = QPainter(self)
                painter.setRenderHint(QPainter.RenderHint.Antialiasing)
                painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
                QtTool.execute_method(self.drawMethod, painter, self.width(), self.height())
                # always ended, even after an error: a painter forgotten blocks the widget
                painter.end()

        def resizeEvent(self, event):
            QtTool.execute_method(self.resizeMethod, self.width(), self.height())

        def mousePressEvent(self, event):
            # a listened widget keeps the touch: without it, the widget which contains it would receive the gesture
            if event.button() == Qt.MouseButton.LeftButton and getattr(self, "sennaTouchListener", None) is not None:
                event.accept()
            else:
                event.ignore()

        def closeEvent(self, event):
            QtTool.execute_method(self.closeMethod)
            event.accept()


    class QtDropListener(QObject):
        """
            listener of the files dropped on a widget: it gives their paths to a method of senna
        """
        def __init__(self, widget: QWidget, dropMethod):
            QObject.__init__(self, widget)
            self.dropMethod = dropMethod
            widget.installEventFilter(self)

        def eventFilter(self, widget, event):
            isUsed = False

            if event.type() in (event.Type.DragEnter, event.Type.DragMove, event.Type.Drop) and event.mimeData().hasUrls():
                # a copy: without it, some file explorers would delete the dropped files
                event.setDropAction(Qt.DropAction.CopyAction)
                event.accept()
                isUsed = True

                if event.type() == event.Type.Drop:
                    paths = [url.toLocalFile() for url in event.mimeData().urls() if url.isLocalFile()]
                    # later: the file explorer waits the end of the drop
                    QtTool.call_in_window(self.dropMethod, paths)

            return isUsed


    class QtTouchListener(QObject):
        """
            listener of the finger (or of the mouse) on a widget: it gives each gesture to a method of senna
            (Qt gives the first finger of a touch screen as a mouse: the two are listened in the same way)
        """
        def __init__(self, widget: QWidget, gestureMethod):
            QObject.__init__(self, widget)
            self.gestureMethod = gestureMethod
            self.startPoint = None
            self.startTime = 0
            self.lastPoint = None
            self.isMoving = False
            self.isLongPress = False
            self.longPressTimer = QTimer(self)
            self.longPressTimer.setSingleShot(True)
            self.longPressTimer.timeout.connect(self.end_long_press_wait)
            widget.installEventFilter(self)

        def give_gesture(self, gesture: str, point: tuple):
            QtTool.execute_method(self.gestureMethod, gesture, point)

        def eventFilter(self, widget, event):
            # False at the end: the event is not blocked, the widget receives it too
            # (getattr: at the end of the program, python can empty the listener before Qt deletes the widget)
            touchIsInProgress = getattr(self, "startPoint", None) is not None

            if event.type() == event.Type.MouseButtonPress and event.button() == Qt.MouseButton.LeftButton:
                self.start_touch(event.position().toTuple())
            # double click: Qt gives it in place of the second press
            elif event.type() == event.Type.MouseButtonDblClick and event.button() == Qt.MouseButton.LeftButton:
                self.start_touch(event.position().toTuple())
            elif event.type() == event.Type.MouseMove and touchIsInProgress:
                self.move_touch(event.position().toTuple())
            elif event.type() == event.Type.MouseButtonRelease and event.button() == Qt.MouseButton.LeftButton and touchIsInProgress:
                self.end_touch(event.position().toTuple())
            elif event.type() == event.Type.Hide and touchIsInProgress:
                # the widget disappears under the finger: the touch is finished without gesture
                self.cancel_touch()

            return False

        def start_touch(self, point: tuple):
            if getattr(self.parent(), "sennaKeepsTouch", False):
                QtTool.stop_touch_scroll(self.parent())

            self.startPoint = point
            self.lastPoint = point
            self.startTime = time.monotonic()
            self.isMoving = False
            self.isLongPress = False
            self.longPressTimer.start(int(TOUCH_LONG_PRESS_DURATION * 1000))
            self.give_gesture(TOUCH_PRESS, point)

        def move_touch(self, point: tuple):
            self.lastPoint = point

            if self.isMoving == False and TouchTool.is_movement(self.startPoint, point):
                self.isMoving = True
                self.longPressTimer.stop()

            if self.isMoving:
                self.give_gesture(TOUCH_DRAG, point)

        def end_long_press_wait(self):
            if self.startPoint is not None and self.isMoving == False:
                self.isLongPress = True
                self.give_gesture(TOUCH_LONG_PRESS, self.lastPoint)

        def end_touch(self, point: tuple):
            gesture = TouchTool.get_gesture(self.startPoint, point, time.monotonic() - self.startTime)
            canGiveGesture = self.isLongPress == False and gesture not in ("", TOUCH_DRAG)

            # the finger began to scroll: Qt ends the touch of the widget with a point very far from the screen
            if max(abs(point[0]), abs(point[1])) > MAX_GRAPHIC_SIZE:
                canGiveGesture = False

            # a finger which moved then came back did not tap
            if self.isMoving and TouchTool.is_movement(self.startPoint, point) == False:
                canGiveGesture = False

            self.cancel_touch()

            if canGiveGesture:
                self.give_gesture(gesture, point)

            self.give_gesture(TOUCH_RELEASE, point)

        def cancel_touch(self):
            self.longPressTimer.stop()
            self.startPoint = None


    class QtActivityListener(QObject):
        """
            listener of everything that the user does in the windows of the program: finger, mouse and keyboard, the elements receive them normally
        """
        def __init__(self, activityMethod):
            QObject.__init__(self, QApplication.instance())
            self.activityMethod = activityMethod
            self.lastPlace = None
            QApplication.instance().installEventFilter(self)

        def eventFilter(self, widget, event):
            # False at the end: the event is not blocked
            # (getattr: at the end of the program, python can empty the listener before Qt deletes it)
            if getattr(self, "activityMethod", None) is not None:
                if event.type() in (QEvent.Type.MouseButtonPress, QEvent.Type.MouseButtonRelease, QEvent.Type.Wheel, QEvent.Type.KeyPress, QEvent.Type.TouchBegin, QEvent.Type.TouchUpdate):
                    QtTool.execute_method(self.activityMethod)
                elif event.type() == QEvent.Type.MouseMove:
                    place = event.globalPosition().toTuple()

                    # Qt gives a movement by itself when an element appears under a mouse which does not move: nobody is there
                    if self.lastPlace is not None and place != self.lastPlace:
                        QtTool.execute_method(self.activityMethod)

                    self.lastPlace = place

            return False


    class QtTextFieldListener(QObject):
        """
            listener of the field where the user writes: it gives the field which receives the keyboard, and says if the finger touched it
            (only this field is listened, not all the widgets: a slow computer does nothing more the rest of the time)
        """
        def __init__(self, fieldMethod, keyMethod=None):
            QObject.__init__(self, QApplication.instance())
            self.fieldMethod = fieldMethod
            self.keyMethod = keyMethod
            self.field = None
            QApplication.instance().focusChanged.connect(self.change_field)
            self.change_field(None, QApplication.focusWidget())

        def change_field(self, oldWidget, newWidget):
            # another program is in front of the window: the user comes back later in the same field
            if newWidget is not None or QApplication.activeWindow() is not None:
                field = newWidget if isinstance(newWidget, QLineEdit) else None

                if field is not self.field:
                    self.leave_field()
                    self.field = field

                    if field is not None:
                        field.installEventFilter(self)
                        # a page can be closed with its field: Qt does not always say that nobody writes anymore
                        field.destroyed.connect(self.forget_field)

                    # later: the finger which gives the keyboard to the field is not finished
                    QtTool.call_in_window(self.give_field, field, False)

        def give_field(self, field, isFinger: bool):
            # the field can be left or deleted since
            if field is self.field:
                QtTool.execute_method(self.fieldMethod, field, isFinger)

        def forget_field(self):
            if getattr(self, "field", None) is not None:
                self.field = None
                QtTool.call_in_window(self.give_field, None, False)

        def leave_field(self):
            if self.field is not None:
                try:
                    self.field.removeEventFilter(self)
                    self.field.destroyed.disconnect(self.forget_field)
                except RuntimeError:
                    # Qt already deleted it
                    pass

                self.field = None

        def eventFilter(self, widget, event):
            # False at the end: the event is not blocked, the field receives it too
            if getattr(self, "fieldMethod", None) is not None:
                if event.type() == QEvent.Type.MouseButtonPress:
                    isFinger = event.source() != Qt.MouseEventSource.MouseEventNotSynthesized or event.pointerType() in (QPointingDevice.PointerType.Finger, QPointingDevice.PointerType.Pen)
                    QtTool.call_in_window(self.give_field, widget, isFinger)
                elif event.type() == QEvent.Type.KeyPress:
                    QtTool.execute_method(self.keyMethod)

            return False


    class QtArrowListener(QObject):
        """
            listener of the arrows of a real keyboard in a window, see QtTool.listen_arrows
        """
        def __init__(self, window: QWidget, arrowMethod):
            QObject.__init__(self, window)
            self.arrowMethod = arrowMethod
            # Qt first gives a key to the window, then to the widget which has the focus
            window.windowHandle().installEventFilter(self)

        def eventFilter(self, widget, event):
            if getattr(self, "arrowMethod", None) is not None and event.type() == QEvent.Type.KeyPress:
                arrow = {Qt.Key.Key_Left: ARROW_LEFT, Qt.Key.Key_Right: ARROW_RIGHT, Qt.Key.Key_Up: ARROW_UP, Qt.Key.Key_Down: ARROW_DOWN}.get(event.key())

                # in a field, the arrows move the place where the user writes
                if arrow is not None and isinstance(QApplication.focusWidget(), QLineEdit) == False:
                    QtTool.execute_method(self.arrowMethod, arrow)

            # the event is not blocked
            return False

    class QtDrawingListener(QObject):
        """
            listener of the drawings of a window without screen: it notes the places which changed, draw_window_changes draws them one time in its picture
            (it listens the whole application: an element can be added in the window at any time)
        """
        def __init__(self, window: QWidget):
            QObject.__init__(self, window)
            self.window = window
            self.picture = QImage()
            self.changedRegion = QRegion(window.rect())
            self.isDrawing = False
            QApplication.instance().installEventFilter(self)

        def note_change(self, widget: QWidget, region):
            self.changedRegion += region.translated(widget.mapTo(self.window, QPoint(0, 0)))

        def eventFilter(self, widget, event):
            isRefused = False

            # (getattr: at the end of the program, python can empty the listener before Qt deletes the window)
            if getattr(self, "isDrawing", True) == False and event.type() in (QEvent.Type.Paint, QEvent.Type.Move, QEvent.Type.Resize):
                if widget.isWidgetType() and widget.window() is self.window:
                    if event.type() == QEvent.Type.Paint:
                        # Qt wants to draw on a screen which does not exist: the work would be done two times
                        self.note_change(widget, event.region())
                        isRefused = True
                    elif widget is not self.window:
                        # the old place of the widget must be drawn again too
                        self.note_change(widget.parentWidget(), QRegion(widget.parentWidget().rect()))

            return isRefused

class QtTool(Tool):
    """
        class contained all basic information/functionality of a qt tool: the only class of senna which speaks to Qt, the library which draws the windows:

            example of use:
                def draw(painter, width, height):
                    QtTool.draw_rectangle(painter, (0, 0, width, height), "#0b0c0f")
                    QtTool.draw_text(painter, (0, 0, width, height), "hello", "#ffffff", size=30, alignment="center")

                QtTool.create_application("my program")
                window = QtTool.create_window("my window", drawMethod=draw)
                QtTool.show_widget(window)
                QtTool.run_application()

            common values:
                area: place of a drawing in its widget, in pixels (tuple: (left, top, width, height))
                color: text with a # and 6 hexadecimal characters: red, green, blue (example: "#ff8a3d")
                opacity: from 0 (invisible) to 100 (nothing is visible behind)
                painter: pencil given by Qt to the drawMethod, it can not be used after the end of the drawMethod

            rules:
                - only the main thread of the program can use the windows: another thread uses call_in_window
                - the methods given to the tool (drawMethod, gestureMethod...) can raise an error: the window continues, and the error is given to the method chosen with set_error_method
                - without Qt or without screen, the methods return their failure value (None, False...): senna continues

            heritage:
                MainClass
                Tool

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

                toolId: int
                toolType: str
                toolName: str
                toolVersion: str
                toolConfig: dict

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str: qtTool)
                    toolName: name of the tool (str: QtTool)
                    toolVersion: version of the tool (str)
                    toolConfig: configuration dictionary of the tool (dict)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            attributes shared by all the instances:
                authorizationsPath: path of the file which keeps the authorizations, see set_authorizations_path (str ("": file in the folder of the user))
                authorizationsLock: lock of this file, for the threads of the program (threading.RLock)

            attributes shared by all the instances:
                errorMethod: method which receives the errors of the methods given to the tool, see set_error_method (method (None: the errors are written in the terminal))
                caller: messenger used by call_in_window, created by create_application (QtCaller)
                foundFamilies: fonts already searched by get_font_family: the search is slow (dict ({names of the fonts: found font}))

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: QtTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: QtTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: QtTool)

                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                        check_number_conformity: method used for check if a value is a usable number: infinite and "not a number" are refused, like True and False (return: bool)
                        check_color_conformity: method used for check if a text is a color: # and 6 hexadecimal characters (example: "#ff8a3d") (return: bool)
                        check_opacity_conformity: method used for check if a value is an opacity: a number from 0 (invisible) to 100 (nothing is visible behind) (return: bool)
                        check_area_conformity: method used for check if a value is an area: (left, top, width, height), the width and the height can not be negative (return: bool)
                        check_size_conformity: method used for check if a value is a size in pixels: a positive number (return: bool)
                        check_widget_conformity: method used for check if a value is a widget of Qt which still exists (return: bool)
                        check_painter_conformity: method used for check if a value is a painter which can draw now (return: bool)

                    is methods:
                        is_qt_installed: method used for know if Qt (PySide6) is installed on the computer (return: bool)
                        is_screen_available: method used for know if the program can open a window: on Linux, a program started by SSH has no screen (return: bool)
                        is_application_created: method used for know if create_application was called in this program (return: bool)
                        is_window_thread: method used for know if the current thread can use the windows: only the one which called create_application can do it (return: bool)
                        is_touch_screen_available: method used for know if the computer has a touch screen (return: bool)

                    get methods:
                        get_qt_version: method used for get the version of Qt (PySide6) (return: str ("" if Qt is not installed))
                        get_screen_size: method used for get the size of the main screen, without the bar of the system (return: tuple ((width, height), (0, 0) if there is no application))
                        get_widget_size: method used for get the size of a widget (return: tuple ((width, height), (0, 0) if the widget is not conform))
                        get_widget_area: method used for get the place of a widget in the one which contains it (return: tuple ((left, top, width, height), (0, 0, 0, 0) if the widget is not conform))
                        get_font_family: method used for get the first font of a list which exists on the computer: the fonts are not the same on Windows, Linux and macOS (return: str ("" if none is found: Qt then uses the font of the computer))
                        get_font: method used for create a font, its size is in pixels: a text keeps the same place on all the screens (return: QFont (None if there is no application or if a value is not conform))
                        get_text_size: method used for get the place taken by a text on one line, before drawing it (return: tuple ((width, height), (0, 0) if the text can not be measured))
                        get_color: method used by the draw methods for create a color of Qt (return: QColor (None if a value is not conform))

                    error methods:
                        set_error_method: method used for choose the method which receives the errors of the methods given to the tool (example: write it in a log) (return: bool (False if the value is not a method))
                        execute_method: method used by the tool for call a method given by the program: an error never stops the window (return: bool (False if the method raised an error))

                    application methods:
                        create_application: method used for prepare Qt, before the creation of the first window: call it in the main thread of the program (return: bool (False if Qt is not installed, if there is no screen, or if it is not the main thread))
                        run_application: method used for show the windows until stop_application, or until the last window is closed: the program waits here (return: int (code given to stop_application, 0 by default, GRAPHIC_FAILURE_CODE if there is no application))
                        stop_application: method used for end run_application, any thread can use it (return: bool (False if there is no application))
                        refresh_application: method used for let the windows work once, during a long work of the main thread (return: bool)

                    thread and time methods:
                        call_in_window: method used for ask to the main thread to call a method: the other threads must use it for change a window (return: bool (False if there is no application or if the value is not a method))
                        start_timer: method used for call a method later, again and again until stop_timer, or only one time with isRepeated=False (return: QTimer (None if the timer can not be started, keep it: the timer stops when nobody uses it))
                        stop_timer: method used for stop a timer created by start_timer (return: bool (False if the value is not a timer))
                        start_animation: method used for move something softly: the method receives the values one after the other, from startValue to endValue, slower at the end (return: QVariantAnimation (None if it can not be started, keep it: the animation stops when nobody uses it))
                        stop_animation: method used for stop an animation created by start_animation: its endMethod is not called (return: bool (False if the value is not an animation))

                    widget methods:
                        create_widget: method used for create an empty widget (return: QtDrawnWidget (None if the widget can not be created))
                        create_window: method used for create a window, never bigger than the screen: show_widget shows it (return: QtDrawnWidget (None if the window can not be created))
                        show_widget: method used for show a widget or a window, on all the screen with isFullScreen=True (example: a tablet on a wall) (return: bool)
                        is_widget_visible: method used for know if a widget is shown (return: bool)
                        hide_widget: method used for hide a widget, show_widget shows it again (return: bool)
                        close_widget: method used for close a window, like the user does (return: bool)
                        delete_widget: method used for remove definitively a widget, Qt deletes it a little later (return: bool)
                        enable_widget: method used for allow or refuse to the user to use a widget (example: a text field) (return: bool)
                        place_widget: method used for place a widget in its parent, or a window on the screen (return: bool)
                        redraw_widget: method used for ask a new drawing of a widget, when a value changed: Qt calls the drawMethod a little later (return: bool)
                        grab_widget: method used for get the picture of a widget, also in a window shown in a browser (return: QPixmap (None if the value is not a widget))
                        save_widget_picture: method used for save a picture of a widget in a file (.png, .jpg), its folder must exist (return: bool)
                        raise_widget: method used for put a widget above the other ones of its window (return: bool)
                        show_window_in_front: method used for show a window above those of the other programs, even if it is hidden or reduced in the bar of the system (return: bool)
                        allow_other_windows: method used by the program touched by the user, just before asking to another one to call show_window_in_front (return: bool (False if windows refuses: this program is not the one used by the user))
                        create_window_picture: method used for create a small picture of what a window shows, in the format jpg (return: bytes (b"" if a value is not conform))
                        give_focus: method used for give the keyboard to a widget, for example to a text field: the user writes without touching it (return: bool)
                        create_blurred_picture: method used for create a blurred picture of what a widget shows: nobody can read its texts anymore (return: QPixmap (None if the picture can not be created))

                    text field methods:
                        create_text_field: method used for create a field where the user writes a text on one line (return: QLineEdit (None if the field can not be created))
                        set_return_method: method used for choose the method called when the user presses the key Enter in a field, it receives nothing (return: bool)
                        set_text_field_style: method used for choose the appearance of a text field: its background is transparent, the widget which contains it draws it (return: bool)
                        set_text_field_text: method used for change the text of a field, the changeMethod is not called (return: bool)
                        set_text_field_number: method used for say that a field only receives a number: a keyboard drawn on the screen shows the digits (return: bool)
                        is_text_field_number: method used for know if a field only receives a number (return: bool)
                        add_text_in_field: method used for write a text at the place of the cursor like a real keyboard does: the selected text is replaced, and the changeMethod is called (return: bool (False if the field is disabled or if a value is not conform))
                        erase_in_field: method used for erase the character before the cursor, or the selected text, like a real keyboard does (return: bool (False if the field is disabled or if the value is not a field))
                        press_return_in_field: method used for do the same work as the key Enter in a field, see set_return_method (return: bool (False if the field is disabled or if the value is not a field))
                        listen_text_fields: method used for know where the user writes in the program, example: for show a keyboard on the screen (return: QtTextFieldListener (None if a value is not a method))
                        stop_listen_text_fields: method used for stop a listener created by listen_text_fields (return: bool)
                        listen_arrows: method used for receive the arrows of a real keyboard pressed in a window, never the ones pressed in a text field (return: QtArrowListener (None if the value is not a method, or if the window was never shown))
                        give_arrow: method used for give to a window an arrow pressed on another keyboard, example: the one of a browser (return: bool (False if a value is not conform))
                        show_field_above: method used for move the content of a window so that a field is above a height (example: the top of a keyboard drawn on the screen) (return: bool (False if a value is not conform, or if the field is not in the window))
                        is_text_field: method used for know if a value is a field created by create_text_field, still in the window (return: bool)
                        set_text_field_own_keys: method used for say that a field has its own keys next to it, example: a PIN pad: the keyboard of the screen does not come (return: bool)
                        has_text_field_own_keys: method used for know if a field has its own keys next to it (return: bool)

                    touch methods:
                        listen_touch: method used for receive the gestures of the finger, or of the mouse, on a widget (see the touch values of globalValues) (return: bool)
                        listen_drop: method used for receive the files and the folders that the user drops on a widget, from the file explorer of the computer (return: bool)
                        choose_folder: method used for ask to the user to choose a folder of the computer, in the window of its system: the method waits its answer (return: str ("" if the user chose nothing, or if there is no window))
                        listen_activity: method used for know that somebody uses the program: each touch, movement of the mouse or key calls a method (return: QtActivityListener (to give to stop_listen_activity, None if it can not be created))
                        stop_listen_activity: method used for stop a listener given by listen_activity (return: bool (False if it is not a listener))
                        stop_listen_touch: method used for stop receiving the gestures of a widget (return: bool (False if the widget was not listened))
                        create_scroll_area: method used for create an area whose content can be higher than itself: the finger or the wheel of the mouse scrolls it (return: QScrollArea (None if the area can not be created))
                        get_scroll_content: method used for get the widget which moves in a scroll area (return: QtDrawnWidget (None if the value is not a scroll area))
                        set_scroll_height: method used for choose the height of the content of a scroll area, never lower than the area (return: bool)
                        scroll_to_top: method used for show the beginning of a scroll area (return: bool)
                        enable_touch_scroll: method used for scroll the content of a scroll area with the finger, like on a phone (return: bool)
                        stop_touch_scroll: method used for stop the movement of the scroll areas which contain a widget: the finger on the screen does not scroll them anymore (return: bool)
                        keep_touch: method used for keep the finger on a listened widget: a movement which begins on it never scrolls the window (return: bool)

                    distant window methods (window shown in a browser, see WebWindow):
                        listen_drawing: method used for follow the changes of a window without screen: draw_window_changes gives them (return: QtDrawingListener (None if the value is not a window))
                        stop_listen_drawing: method used for stop following the changes of a window (return: bool)
                        draw_window_changes: method used for draw in the picture of the listener the places of the window which changed since the last call (return: list of tuple (left, top, width, height))
                        get_picture_size: method used for get the size of a picture, in points of the screen (return: tuple ((width, height), (0, 0) if the value is not a picture))
                        get_changed_areas: method used for compare two pictures of the same size, by squares (return: list of tuple (left, top, width, height))
                        compress_picture: method used for transform a part of a picture in the format jpg (return: bytes (b"" if a value is not conform))
                        resize_widget: method used for change the size of a window (return: bool)
                        give_touch: method used for give to a window the touch of a finger which is on another screen (return: bool (False if a value is not conform))
                        give_wheel: method used for give to a window the wheel of a mouse which is on another screen: what is under the mouse is scrolled (return: bool (False if a value is not conform, or if nothing can be scrolled there))
                        get_kept_areas: method used for get the places of a window which keep the finger, see keep_touch (return: list of [left, top, width, height])
                        get_text_fields: method used for get the fields of a window where the user can write (return: list of QLineEdit)
                        is_field_reachable: method used for know if the user sees a field: it is not scrolled out of the window, and nothing is above it (return: bool)
                        describe_text_field: method used for get the place and the text of a field, a hidden text (example: a password) is never given (return: dict ({} if a value is not conform))
                        write_text_field: method used for write in a field like the user does: the changeMethod is called (return: bool)

                    draw methods:
                        draw_rectangle: method used for draw a full rectangle (return: bool)
                        draw_border: method used for draw only the border of a rectangle, its center stays empty (return: bool)
                        draw_shadow: method used for draw a soft shadow around an area, before drawing the area (return: bool)
                        draw_light: method used for draw a light in the center of an area, it disappears softly before the borders (return: bool)
                        draw_text: method used for draw a text on one line, in the middle of the height of an area: a too long text ends with "..." (return: bool)
                        draw_line: method used for draw a line which goes through several points: [(x, y), (x, y)...] (return: bool)
                        draw_polygon: method used for fill the area between several points: [(x, y), (x, y)...] (return: bool)
                        draw_circle: method used for draw a full circle (return: bool)
                        draw_color_wheel: method used for draw a circle with all the colors: pure on the border, white in the center (return: bool)
                        draw_arc: method used for draw the line of a round gauge, open at the bottom (return: bool)

                    picture methods:
                        get_pixel_ratio: method used for get the precision of the screen where a painter draws: 2 for a very precise screen, see create_picture (return: float (1.0 if the painter can not draw))
                        create_picture: method used for draw in memory: a heavy drawing is done one time, then draw_picture shows it quickly (return: QPixmap (None if the picture can not be created or if the drawMethod raised an error))
                        load_picture: method used for read a picture in a file (.png, .jpg...) (return: QPixmap (None if the file is not found or is not a picture))
                        read_picture: method used for read a picture received from another program (.png, .jpg...) (return: QPixmap (None if the data is not a picture))
                        load_vector_picture: method used for read a vector picture (.svg) in a file: it stays precise with all the sizes (return: QSvgRenderer (None if the file is not a vector picture, or if this part of Qt is not installed))
                        draw_vector_picture: method used for draw a picture given by load_vector_picture, stretched to the size of the area (return: bool)
                        draw_picture: method used for draw a picture given by create_picture or load_picture, stretched to the size of the area (return: bool)
    """

    errorMethod = None
    caller = None
    foundFamilies = {}

    def __init__(self, toolId: int = 1, toolType: str = "qtTool", toolName: str = "QtTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "QtTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "QtTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Tool.__init__(self,
                          toolId=toolId,
                          toolType=toolType,
                          toolName=toolName,
                          toolVersion=toolVersion,
                          toolConfig=toolConfig,
                          id=id,
                          readOnly=readOnly,
                          classType=classType,
                          description=description,
                          extraData=extraData,
                          classId=classId,
                          classLevel=classLevel,
                          classCode=classCode,
                          className=className,
                          isActive=isActive,
                          instanceVersion=instanceVersion,
                          classDescription=classDescription,
                          tags=tags,
                          sourceName=sourceName,
                          timeToLive=timeToLive,
                          priority=priority
                          )
        except Exception as error:
            raise error

    ###static methods###
    """init methods"""
    """check methods"""
    @staticmethod
    def check_number_conformity(value):
        """
            method used for check if a value is a usable number: infinite and "not a number" are refused, like True and False

                return:
                    bool
        """
        numberIsConform = False

        if QtTool.check_attribute_type_conformity(value, (int, float)) and QtTool.check_attribute_type_conformity(value, bool) == False:
            # the size is limited: Qt does not accept the very big numbers
            if -MAX_GRAPHIC_SIZE <= value <= MAX_GRAPHIC_SIZE:
                numberIsConform = True

        return numberIsConform

    @staticmethod
    def check_color_conformity(color: str):
        """
            method used for check if a text is a color: # and 6 hexadecimal characters (example: "#ff8a3d")

                return:
                    bool
        """
        colorIsConform = False

        if QtTool.check_attribute_type_conformity(color, str) and re.fullmatch("#[0-9a-fA-F]{6}", color) is not None:
            colorIsConform = True

        return colorIsConform

    @staticmethod
    def check_opacity_conformity(opacity):
        """
            method used for check if a value is an opacity: a number from 0 (invisible) to 100 (nothing is visible behind)

                return:
                    bool
        """
        return QtTool.check_number_conformity(opacity) and 0 <= opacity <= 100

    @staticmethod
    def check_area_conformity(area: tuple):
        """
            method used for check if a value is an area: (left, top, width, height), the width and the height can not be negative

                return:
                    bool
        """
        areaIsConform = False

        if QtTool.check_attribute_type_conformity(area, (tuple, list)) and len(area) == 4:
            if all(QtTool.check_number_conformity(value) for value in area) and area[2] >= 0 and area[3] >= 0:
                areaIsConform = True

        return areaIsConform

    @staticmethod
    def check_size_conformity(size):
        """
            method used for check if a value is a size in pixels: a positive number

                return:
                    bool
        """
        return QtTool.check_number_conformity(size) and size > 0

    @staticmethod
    def check_widget_conformity(widget):
        """
            method used for check if a value is a widget of Qt which still exists
            (Qt can delete a widget, for example with its parent: python keeps an empty object)

                return:
                    bool
        """
        widgetIsConform = False

        if QT_IS_INSTALLED and QtTool.check_attribute_type_conformity(widget, QWidget):
            try:
                widget.objectName()
                widgetIsConform = True
            except RuntimeError:
                widgetIsConform = False

        return widgetIsConform

    @staticmethod
    def check_painter_conformity(painter):
        """
            method used for check if a value is a painter which can draw now

                return:
                    bool
        """
        return QT_IS_INSTALLED and QtTool.check_attribute_type_conformity(painter, QPainter) and painter.isActive()

    """is methods"""
    @staticmethod
    def is_qt_installed():
        """
            method used for know if Qt (PySide6) is installed on the computer

                return:
                    bool
        """
        return QT_IS_INSTALLED

    @staticmethod
    def is_screen_available():
        """
            method used for know if the program can open a window: on Linux, a program started by SSH has no screen

                return:
                    bool
        """
        screenIsAvailable = True

        # QT_QPA_PLATFORM: screen chosen by the user for Qt (example: "offscreen", used by the tests)
        if sys.platform not in ("win32", "darwin"):
            screenIsAvailable = any(os.environ.get(name, "") != "" for name in ("DISPLAY", "WAYLAND_DISPLAY", "QT_QPA_PLATFORM"))

        return screenIsAvailable

    @staticmethod
    def is_application_created():
        """
            method used for know if create_application was called in this program

                return:
                    bool
        """
        return QT_IS_INSTALLED and QtTool.check_attribute_type_conformity(QApplication.instance(), QApplication)

    @staticmethod
    def is_window_thread():
        """
            method used for know if the current thread can use the windows: only the one which called create_application can do it

                return:
                    bool
        """
        return QtTool.is_application_created() and QThread.currentThread() == QApplication.instance().thread()

    @staticmethod
    def is_touch_screen_available():
        """
            method used for know if the computer has a touch screen

                return:
                    bool
        """
        touchScreenIsAvailable = False

        if QtTool.is_application_created():
            touchScreenIsAvailable = any(device.type() == QInputDevice.DeviceType.TouchScreen for device in QInputDevice.devices())

        return touchScreenIsAvailable

    """get methods"""
    @staticmethod
    def get_qt_version():
        """
            method used for get the version of Qt (PySide6)

                return:
                    str ("" if Qt is not installed)
        """
        version = ""

        if QT_IS_INSTALLED:
            version = PySide6.__version__

        return version

    @staticmethod
    def get_screen_size():
        """
            method used for get the size of the main screen, without the bar of the system

                return:
                    tuple ((width, height), (0, 0) if there is no application)
        """
        screenSize = (0, 0)

        if QtTool.is_application_created() and QApplication.primaryScreen() is not None:
            screenSize = QApplication.primaryScreen().availableGeometry().size().toTuple()

        return screenSize

    @staticmethod
    def get_widget_size(widget):
        """
            method used for get the size of a widget

                return:
                    tuple ((width, height), (0, 0) if the widget is not conform)
        """
        widgetSize = (0, 0)

        if QtTool.check_widget_conformity(widget):
            widgetSize = widget.size().toTuple()

        return widgetSize

    @staticmethod
    def get_widget_area(widget):
        """
            method used for get the place of a widget in the one which contains it

                return:
                    tuple ((left, top, width, height), (0, 0, 0, 0) if the widget is not conform)
        """
        widgetArea = (0, 0, 0, 0)

        if QtTool.check_widget_conformity(widget):
            widgetArea = widget.geometry().getRect()

        return widgetArea

    @staticmethod
    def get_font_family(families: list):
        """
            method used for get the first font of a list which exists on the computer: the fonts are not the same on Windows, Linux and macOS

                return:
                    str ("" if none is found: Qt then uses the font of the computer)
        """
        foundFamily = ""

        if QtTool.is_application_created() and QtTool.check_attribute_type_conformity(families, (list, tuple)) and all(QtTool.check_attribute_type_conformity(family, str) for family in families):
            # the search is slow and the fonts do not change: the result is kept for the next drawings
            if tuple(families) not in QtTool.foundFamilies:
                availableFamilies = QFontDatabase.families()

                for family in families:
                    if foundFamily == "" and family in availableFamilies:
                        foundFamily = family

                QtTool.foundFamilies[tuple(families)] = foundFamily

            foundFamily = QtTool.foundFamilies[tuple(families)]

        return foundFamily

    @staticmethod
    def get_font(size, families: list = None, isBold: bool = False):
        """
            method used for create a font, its size is in pixels: a text keeps the same place on all the screens

                return:
                    QFont (None if there is no application or if a value is not conform)
        """
        font = None

        if QtTool.is_application_created() and QtTool.check_size_conformity(size) and QtTool.check_attribute_type_conformity(isBold, bool):
            font = QFont()
            family = QtTool.get_font_family(families)

            if family != "":
                font.setFamily(family)

            # Qt refuses a size of 0
            font.setPixelSize(max(1, round(size)))
            font.setBold(isBold)

        return font

    @staticmethod
    def get_text_size(text: str, size, families: list = None, isBold: bool = False):
        """
            method used for get the place taken by a text on one line, before drawing it

                return:
                    tuple ((width, height), (0, 0) if the text can not be measured)
        """
        textSize = (0, 0)
        font = QtTool.get_font(size, families, isBold)

        if font is not None and QtTool.check_attribute_type_conformity(text, str):
            measure = QFontMetricsF(font)
            textSize = (measure.horizontalAdvance(text), measure.height())

        return textSize

    @staticmethod
    def get_color(color: str, opacity=100):
        """
            method used by the draw methods for create a color of Qt

                return:
                    QColor (None if a value is not conform)
        """
        qtColor = None

        if QT_IS_INSTALLED and QtTool.check_color_conformity(color) and QtTool.check_opacity_conformity(opacity):
            qtColor = QColor(color)
            qtColor.setAlphaF(opacity / 100)

        return qtColor

    """error methods"""
    @staticmethod
    def set_error_method(errorMethod):
        """
            method used for choose the method which receives the errors of the methods given to the tool (example: write it in a log)
            (it receives the error; None: the errors are written in the terminal)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if errorMethod is None or callable(errorMethod):
            QtTool.errorMethod = errorMethod
            success = True

        return success

    @staticmethod
    def execute_method(method, *values):
        """
            method used by the tool for call a method given by the program: an error never stops the window
            (None is accepted: nothing is called)

                return:
                    bool (False if the method raised an error)
        """
        success = False

        try:
            if method is not None:
                method(*values)

            success = True
        except Exception as error:
            try:
                if QtTool.errorMethod is None:
                    traceback.print_exception(error)
                else:
                    QtTool.errorMethod(error)
            except Exception:
                # the errorMethod has an error too: nobody can receive it, except the terminal
                traceback.print_exc()

        return success

    """application methods"""
    @staticmethod
    def create_application(applicationName: str = "senna"):
        """
            method used for prepare Qt, before the creation of the first window: call it in the main thread of the program
            (only one application can exist in a program: the next calls give True and change nothing)

                return:
                    bool (False if Qt is not installed, if there is no screen, or if it is not the main thread)
        """
        success = False

        if QtTool.is_application_created():
            success = True

        # without screen, Qt stops the whole program: it must be checked before
        elif QT_IS_INSTALLED and QtTool.is_screen_available() and QtTool.check_attribute_type_conformity(applicationName, str):
            if threading.current_thread() is threading.main_thread():
                application = QApplication([applicationName])
                application.setApplicationName(applicationName)
                QtTool.caller = QtCaller()
                success = True

        return success

    @staticmethod
    def run_application():
        """
            method used for show the windows until stop_application, or until the last window is closed: the program waits here

                return:
                    int (code given to stop_application, 0 by default, GRAPHIC_FAILURE_CODE if there is no application)
        """
        exitCode = GRAPHIC_FAILURE_CODE

        if QtTool.is_window_thread():
            exitCode = QApplication.exec()

        return exitCode

    @staticmethod
    def stop_application(exitCode: int = 0):
        """
            method used for end run_application, any thread can use it

                return:
                    bool (False if there is no application)
        """
        success = False

        if QtTool.is_application_created() and QtTool.check_attribute_type_conformity(exitCode, int):
            success = QtTool.call_in_window(QApplication.exit, exitCode)

        return success

    @staticmethod
    def refresh_application():
        """
            method used for let the windows work once, during a long work of the main thread
            (a long work must rather be done in another thread, which uses call_in_window)

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread():
            QApplication.processEvents()
            success = True

        return success

    """thread and time methods"""
    @staticmethod
    def call_in_window(method, *values):
        """
            method used for ask to the main thread to call a method: the other threads must use it for change a window
            (the method is called a little later: its result is not given)

                return:
                    bool (False if there is no application or if the value is not a method)
        """
        success = False

        if QtTool.is_application_created() and QtTool.caller is not None and callable(method):
            QtTool.caller.callAsked.emit(method, values)
            success = True

        return success

    @staticmethod
    def start_timer(method, interval, isRepeated: bool = True):
        """
            method used for call a method later, again and again until stop_timer, or only one time with isRepeated=False
            (interval: in seconds)

                return:
                    QTimer (None if the timer can not be started, keep it: the timer stops when nobody uses it)
        """
        timer = None

        if QtTool.is_window_thread() and callable(method) and QtTool.check_number_conformity(interval) and interval >= 0:
            if QtTool.check_attribute_type_conformity(isRepeated, bool):
                timer = QTimer()
                timer.setSingleShot(isRepeated == False)
                timer.timeout.connect(lambda: QtTool.execute_method(method))
                timer.start(round(interval * 1000))

        return timer

    @staticmethod
    def start_animation(method, startValue, endValue, duration, endMethod=None):
        """
            method used for move something softly: the method receives the values one after the other, from startValue to endValue, slower at the end
            (duration: in seconds, endMethod: called at the end, without value)

                return:
                    QVariantAnimation (None if it can not be started, keep it: the animation stops when nobody uses it)
        """
        animation = None

        if QtTool.is_window_thread() and callable(method) and (endMethod is None or callable(endMethod)):
            if all(QtTool.check_number_conformity(value) for value in (startValue, endValue, duration)) and duration >= 0:
                animation = QVariantAnimation()
                animation.setDuration(round(duration * 1000))
                animation.setStartValue(float(startValue))
                animation.setEndValue(float(endValue))
                animation.setEasingCurve(QEasingCurve.Type.OutCubic)
                animation.valueChanged.connect(lambda value: QtTool.execute_method(method, value))

                if endMethod is not None:
                    animation.finished.connect(lambda: QtTool.execute_method(endMethod))

                animation.start()

        return animation

    @staticmethod
    def stop_animation(animation):
        """
            method used for stop an animation created by start_animation: its endMethod is not called

                return:
                    bool (False if the value is not an animation)
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_attribute_type_conformity(animation, QVariantAnimation):
            # without it, Qt calls the methods again with the last value
            animation.blockSignals(True)
            animation.stop()
            success = True

        return success

    @staticmethod
    def stop_timer(timer):
        """
            method used for stop a timer created by start_timer

                return:
                    bool (False if the value is not a timer)
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_attribute_type_conformity(timer, QTimer):
            timer.stop()
            success = True

        return success

    """widget methods"""
    @staticmethod
    def create_widget(parent=None, drawMethod=None, closeMethod=None, resizeMethod=None):
        """
            method used for create an empty widget
                - parent: widget which contains the new one (None: the widget is a window)
                - drawMethod: method called each time the widget must be drawn, it receives (painter, width, height)
                - closeMethod: method called when the user closes the window
                - resizeMethod: method called when the size changes, it receives (width, height)

                return:
                    QtDrawnWidget (None if the widget can not be created)
        """
        widget = None

        if QtTool.is_window_thread() and (parent is None or QtTool.check_widget_conformity(parent)):
            if all(method is None or callable(method) for method in (drawMethod, closeMethod, resizeMethod)):
                widget = QtDrawnWidget(parent, drawMethod, closeMethod, resizeMethod)

        return widget

    @staticmethod
    def create_window(title: str, width: int = GRAPHIC_WINDOW_WIDTH, height: int = GRAPHIC_WINDOW_HEIGHT, drawMethod=None, closeMethod=None, resizeMethod=None):
        """
            method used for create a window, never bigger than the screen: show_widget shows it

                return:
                    QtDrawnWidget (None if the window can not be created)
        """
        window = None

        if QtTool.check_attribute_type_conformity(title, str) and QtTool.check_size_conformity(width) and QtTool.check_size_conformity(height):
            window = QtTool.create_widget(None, drawMethod, closeMethod, resizeMethod)

            if window is not None:
                screenWidth, screenHeight = QtTool.get_screen_size()
                window.setWindowTitle(title)
                window.resize(round(min(width, screenWidth)), round(min(height, screenHeight)))

        return window

    @staticmethod
    def show_widget(widget, isFullScreen: bool = False):
        """
            method used for show a widget or a window, on all the screen with isFullScreen=True (example: a tablet on a wall), or in its frame again with isFullScreen=False

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget) and QtTool.check_attribute_type_conformity(isFullScreen, bool):
            if isFullScreen:
                widget.showFullScreen()
            elif widget.isFullScreen():
                # show keeps the full screen: only showNormal gives back the frame and the first size of the window
                widget.showNormal()
            else:
                widget.show()

            success = True

        return success

    @staticmethod
    def is_widget_visible(widget):
        """
            method used for know if a widget is shown: False if one of the widgets which contain it is hidden

                return:
                    bool
        """
        return QtTool.is_window_thread() and QtTool.check_widget_conformity(widget) and widget.isVisible()

    @staticmethod
    def hide_widget(widget):
        """
            method used for hide a widget, show_widget shows it again

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget):
            widget.hide()
            success = True

        return success

    @staticmethod
    def close_widget(widget):
        """
            method used for close a window, like the user does

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget):
            success = widget.close()

        return success

    @staticmethod
    def delete_widget(widget):
        """
            method used for remove definitively a widget, Qt deletes it a little later

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget):
            widget.hide()
            widget.deleteLater()
            success = True

        return success

    @staticmethod
    def enable_widget(widget, isEnabled: bool = True):
        """
            method used for allow or refuse to the user to use a widget (example: a text field)

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget) and QtTool.check_attribute_type_conformity(isEnabled, bool):
            widget.setEnabled(isEnabled)
            success = True

        return success

    @staticmethod
    def place_widget(widget, area: tuple):
        """
            method used for place a widget in its parent, or a window on the screen

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget) and QtTool.check_area_conformity(area):
            widget.setGeometry(*[round(value) for value in area])
            success = True

        return success

    @staticmethod
    def redraw_widget(widget):
        """
            method used for ask a new drawing of a widget, when a value changed: Qt calls the drawMethod a little later

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget):
            widget.update()
            success = True

        return success

    @staticmethod
    def grab_widget(widget):
        """
            method used for get the picture of a widget, also in a window shown in a browser: its listener lets Qt draw during this time, see listen_drawing

                return:
                    QPixmap (None if the value is not a widget)
        """
        picture = None

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget):
            listeners = [listener for listener in widget.window().children() if isinstance(listener, QtDrawingListener)]

            try:
                for listener in listeners:
                    listener.isDrawing = True

                picture = widget.grab()
            finally:
                for listener in listeners:
                    listener.isDrawing = False

        return picture

    @staticmethod
    def save_widget_picture(widget, filePath: str):
        """
            method used for save a picture of a widget in a file (.png, .jpg), its folder must exist

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget) and QtTool.check_attribute_type_conformity(filePath, str):
            success = QtTool.grab_widget(widget).save(filePath)

        return success

    @staticmethod
    def raise_widget(widget):
        """
            method used for put a widget above the other ones of its window

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget):
            widget.raise_()
            success = True

        return success

    @staticmethod
    def show_window_in_front(window):
        """
            method used for show a window above those of the other programs, even if it is hidden or reduced in the bar of the system

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(window):
            if window.isMinimized():
                window.setWindowState(window.windowState() & ~Qt.WindowState.WindowMinimized)
            elif window.isVisible() and QApplication.platformName().startswith("wayland"):
                # wayland (Raspberry) refuses that a program puts its window in front: only a window which appears is above the others
                window.hide()

            window.show()
            window.raise_()
            window.activateWindow()
            success = True

        return success

    @staticmethod
    def allow_other_windows():
        """
            method used by the program touched by the user, just before asking to another one to call show_window_in_front
            (windows refuses it without this authorization, the other systems do not need it)

                return:
                    bool (False if windows refuses: this program is not the one used by the user)
        """
        success = True

        if sys.platform == "win32":
            success = ctypes.windll.user32.AllowSetForegroundWindow(WINDOWS_ALL_PROGRAMS) != 0

        return success

    @staticmethod
    def create_window_picture(window, width: int, height: int, quality: int = WEB_PICTURE_QUALITY):
        """
            method used for create a small picture of what a window shows, in the format jpg, example: for show it in another program
            (width, height: maximum size, the picture keeps the shape of the window)

                return:
                    bytes (b"" if a value is not conform)
        """
        data = b""

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(window) and QtTool.check_size_conformity(width) and QtTool.check_size_conformity(height):
            image = QtTool.grab_widget(window).toImage()

            if image.isNull() == False:
                image.setDevicePixelRatio(1)

                if image.width() > width or image.height() > height:
                    image = image.scaled(int(width), int(height), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)

                data = QtTool.compress_picture(image, (0, 0, image.width(), image.height()), quality)

        return data

    @staticmethod
    def give_focus(widget):
        """
            method used for give the keyboard to a widget, for example to a text field: the user writes without touching it

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget):
            widget.setFocus()
            success = True

        return success

    @staticmethod
    def create_blurred_picture(widget, strength: int = GRAPHIC_BLUR_STRENGTH):
        """
            method used for create a blurred picture of what a widget shows: nobody can read its texts anymore
            (strength: number of times that the picture is divided by two, then enlarged; the details are really lost, they are not only hidden)

                return:
                    QPixmap (None if the picture can not be created)
        """
        picture = None

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget) and QtTool.check_attribute_type_conformity(strength, int) and 0 < strength <= GRAPHIC_BLUR_MAX_STRENGTH:
            image = QtTool.grab_widget(widget).toImage()

            if image.isNull() == False:
                width, height = (image.width(), image.height())
                sizes = [(max(1, width >> step), max(1, height >> step)) for step in range(strength + 1)]

                # smaller and smaller, then bigger and bigger: each step mixes the neighbour colors
                for newSize in sizes[1:] + sizes[-2::-1]:
                    image = image.scaled(*newSize, Qt.AspectRatioMode.IgnoreAspectRatio, Qt.TransformationMode.SmoothTransformation)

                picture = QPixmap.fromImage(image)

        return picture

    """text field methods"""
    @staticmethod
    def create_text_field(parent, text: str = "", placeholder: str = "", isHidden: bool = False, maxLength: int = GRAPHIC_TEXT_MAX_LENGTH, changeMethod=None):
        """
            method used for create a field where the user writes a text on one line
                - placeholder: text shown when the field is empty
                - isHidden: the characters are replaced by points (example: a password)
                - changeMethod: method called at each change made by the user, it receives the text

                return:
                    QLineEdit (None if the field can not be created)
        """
        field = None

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(parent) and (changeMethod is None or callable(changeMethod)):
            if all(QtTool.check_attribute_type_conformity(value, str) for value in (text, placeholder)) and QtTool.check_attribute_type_conformity(isHidden, bool):
                if QtTool.check_attribute_type_conformity(maxLength, int) and 0 < maxLength <= GRAPHIC_TEXT_MAX_LENGTH:
                    field = QLineEdit(parent)
                    field.setMaxLength(maxLength)
                    field.setText(text)
                    field.setPlaceholderText(placeholder)

                    if isHidden:
                        field.setEchoMode(QLineEdit.EchoMode.Password)

                    # textEdited: the changes made by the program are not given
                    field.textEdited.connect(lambda newText: QtTool.execute_method(changeMethod, newText))

        return field

    @staticmethod
    def set_return_method(field, returnMethod):
        """
            method used for choose the method called when the user presses the key Enter in a field, it receives nothing

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(field) and QtTool.check_attribute_type_conformity(field, QLineEdit) and callable(returnMethod):
            field.returnPressed.connect(lambda: QtTool.execute_method(returnMethod))
            success = True

        return success

    @staticmethod
    def set_text_field_number(field, isNumber: bool = True):
        """
            method used for say that a field only receives a number: a keyboard drawn on the screen shows the digits

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(field) and QtTool.check_attribute_type_conformity(field, QLineEdit) and QtTool.check_attribute_type_conformity(isNumber, bool):
            hints = field.inputMethodHints() & ~Qt.InputMethodHint.ImhFormattedNumbersOnly

            if isNumber:
                hints = hints | Qt.InputMethodHint.ImhFormattedNumbersOnly

            field.setInputMethodHints(hints)
            success = True

        return success

    @staticmethod
    def is_text_field_number(field):
        """
            method used for know if a field only receives a number

                return:
                    bool
        """
        isNumber = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(field) and QtTool.check_attribute_type_conformity(field, QLineEdit):
            isNumber = bool(field.inputMethodHints() & Qt.InputMethodHint.ImhFormattedNumbersOnly)

        return isNumber

    @staticmethod
    def set_text_field_own_keys(field, hasOwnKeys: bool = True):
        """
            method used for say that a field has its own keys next to it, example: a PIN pad: the keyboard of the screen does not come

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.is_text_field(field) and QtTool.check_attribute_type_conformity(hasOwnKeys, bool):
            field.setProperty("hasOwnKeys", hasOwnKeys)
            success = True

        return success

    @staticmethod
    def has_text_field_own_keys(field):
        """
            method used for know if a field has its own keys next to it

                return:
                    bool
        """
        return QtTool.is_window_thread() and QtTool.is_text_field(field) and field.property("hasOwnKeys") is True

    @staticmethod
    def add_text_in_field(field, text: str):
        """
            method used for write a text at the place of the cursor like a real keyboard does: the selected text is replaced, and the changeMethod is called

                return:
                    bool (False if the field is disabled or if a value is not conform)
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(field) and QtTool.check_attribute_type_conformity(field, QLineEdit) and QtTool.check_attribute_type_conformity(text, str):
            if field.isEnabled():
                # Qt calls the changeMethod itself, like for a real key
                field.insert(text)
                success = True

        return success

    @staticmethod
    def erase_in_field(field):
        """
            method used for erase the character before the cursor, or the selected text, like a real keyboard does

                return:
                    bool (False if the field is disabled or if the value is not a field)
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(field) and QtTool.check_attribute_type_conformity(field, QLineEdit):
            if field.isEnabled():
                # Qt calls the changeMethod itself, like for a real key
                field.backspace()
                success = True

        return success

    @staticmethod
    def press_return_in_field(field):
        """
            method used for do the same work as the key Enter in a field, see set_return_method

                return:
                    bool (False if the field is disabled or if the value is not a field)
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(field) and QtTool.check_attribute_type_conformity(field, QLineEdit):
            if field.isEnabled():
                field.returnPressed.emit()
                success = True

        return success

    @staticmethod
    def listen_text_fields(fieldMethod, keyMethod=None):
        """
            method used for know where the user writes in the program, example: for show a keyboard on the screen
                - fieldMethod: receives the field and True if the finger touched it, each time the user comes in a field or touches it again; (None, False) when there is no field anymore
                - keyMethod: receives nothing, called when the user writes with a real keyboard (the key is never given)

                return:
                    QtTextFieldListener (None if a value is not a method)
        """
        listener = None

        if QtTool.is_window_thread() and callable(fieldMethod) and (keyMethod is None or callable(keyMethod)):
            listener = QtTextFieldListener(fieldMethod, keyMethod)

        return listener

    @staticmethod
    def stop_listen_text_fields(listener):
        """
            method used for stop a listener created by listen_text_fields

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_attribute_type_conformity(listener, QtTextFieldListener):
            QApplication.instance().focusChanged.disconnect(listener.change_field)
            listener.leave_field()
            listener.fieldMethod = None
            listener.keyMethod = None
            listener.deleteLater()
            success = True

        return success

    @staticmethod
    def listen_arrows(window, arrowMethod):
        """
            method used for receive the arrows of a real keyboard pressed in a window, never the ones pressed in a text field
            (arrowMethod: receives ARROW_LEFT, ARROW_RIGHT, ARROW_UP or ARROW_DOWN)

                return:
                    QtArrowListener (None if the value is not a method, or if the window was never shown)
        """
        listener = None

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(window) and window.windowHandle() is not None and callable(arrowMethod):
            listener = QtArrowListener(window, arrowMethod)

        return listener

    @staticmethod
    def give_arrow(window, arrow: str):
        """
            method used for give to a window an arrow pressed on another keyboard, example: the one of a browser

                return:
                    bool (False if a value is not conform)
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(window) and window.windowHandle() is not None and arrow in ARROWS:
            key = {ARROW_LEFT: Qt.Key.Key_Left, ARROW_RIGHT: Qt.Key.Key_Right, ARROW_UP: Qt.Key.Key_Up, ARROW_DOWN: Qt.Key.Key_Down}[arrow]

            for eventType in (QEvent.Type.KeyPress, QEvent.Type.KeyRelease):
                QApplication.sendEvent(window.windowHandle(), QKeyEvent(eventType, key, Qt.KeyboardModifier.NoModifier))

            success = True

        return success

    @staticmethod
    def show_field_above(window, field, height, margin=0):
        """
            method used for move the content of a window so that a field is above a height (example: the top of a keyboard drawn on the screen)
            (a scroll area becomes smaller and goes to the field, another widget goes up: the program places them again when the keyboard leaves)

                return:
                    bool (False if a value is not conform, or if the field is not in the window)
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(window) and QtTool.check_widget_conformity(field):
            if window.isAncestorOf(field) and all(QtTool.check_number_conformity(value) and value >= 0 for value in (height, margin)):
                # the widget placed directly in the window, which contains the field
                block = field

                while block.parentWidget() is not window:
                    block = block.parentWidget()

                if isinstance(block, QScrollArea) and height > block.y():
                    block.resize(block.width(), min(block.height(), round(height) - block.y()))
                    QScroller.scroller(block.viewport()).stop()
                    # the bottom of the field: ensureWidgetVisible only shows its cursor
                    block.ensureVisible(0, field.mapTo(block.widget(), QPoint(0, field.height())).y(), 0, round(margin))

                bottom = field.mapTo(window, QPoint(0, field.height())).y() + margin

                if bottom > height:
                    block.move(block.x(), round(block.y() - (bottom - height)))

                success = True

        return success

    @staticmethod
    def is_text_field(widget):
        """
            method used for know if a value is a field created by create_text_field, still in the window

                return:
                    bool
        """
        return QtTool.is_qt_installed() and QtTool.check_widget_conformity(widget) and QtTool.check_attribute_type_conformity(widget, QLineEdit)

    @staticmethod
    def set_text_field_style(field, textColor: str, selectionColor: str, size=14, families: list = None):
        """
            method used for choose the appearance of a text field: its background is transparent, the widget which contains it draws it

                return:
                    bool
        """
        success = False
        font = QtTool.get_font(size, families)

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(field) and QtTool.check_attribute_type_conformity(field, QLineEdit) and font is not None:
            # the colors are checked: a text can not add another rule in the style
            if QtTool.check_color_conformity(textColor) and QtTool.check_color_conformity(selectionColor):
                field.setFont(font)
                field.setStyleSheet(f"QLineEdit {{ background: transparent; border: none; color: {textColor}; selection-background-color: {selectionColor}; }}")
                success = True

        return success

    @staticmethod
    def set_text_field_text(field, text: str):
        """
            method used for change the text of a field, the changeMethod is not called

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(field) and QtTool.check_attribute_type_conformity(field, QLineEdit) and QtTool.check_attribute_type_conformity(text, str):
            # the cursor of the user does not move if nothing changes
            if field.text() != text:
                field.setText(text)

            success = True

        return success

    """touch methods"""
    @staticmethod
    def listen_touch(widget, gestureMethod):
        """
            method used for receive the gestures of the finger, or of the mouse, on a widget (see the touch values of globalValues)
            (gestureMethod receives the name of the gesture and its point: ("tap", (x, y)), its order is: press, drag..., gesture, release)

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget) and callable(gestureMethod):
            # only one method by widget: the new one replaces the old one
            QtTool.stop_listen_touch(widget)
            widget.sennaTouchListener = QtTouchListener(widget, gestureMethod)
            success = True

        return success

    @staticmethod
    def listen_drop(widget, dropMethod):
        """
            method used for receive the files and the folders that the user drops on a widget, from the file explorer of the computer
            (dropMethod: receives the list of their paths, nothing is copied or moved by Qt)

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget) and callable(dropMethod):
            widget.setAcceptDrops(True)
            # kept by the widget: python would delete it
            widget.sennaDropListener = QtDropListener(widget, dropMethod)
            success = True

        return success

    @staticmethod
    def choose_folder(title: str = "", parentWidget=None):
        """
            method used for ask to the user to choose a folder of the computer, in the window of its system: the method waits its answer

                return:
                    str ("" if the user chose nothing, or if there is no window)
        """
        path = ""

        if QtTool.is_window_thread() and QtTool.check_attribute_type_conformity(title, str):
            path = QFileDialog.getExistingDirectory(parentWidget, title)

        return path

    @staticmethod
    def listen_activity(activityMethod):
        """
            method used for know that somebody uses the program: each touch, movement of the mouse or key calls a method
            (example: a screen which locks itself when nobody uses it; the method receives nothing and must be very short)

                return:
                    QtActivityListener (to give to stop_listen_activity, None if it can not be created)
        """
        listener = None

        if QtTool.is_window_thread() and callable(activityMethod):
            listener = QtActivityListener(activityMethod)

        return listener

    @staticmethod
    def stop_listen_activity(listener):
        """
            method used for stop a listener given by listen_activity

                return:
                    bool (False if it is not a listener)
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_attribute_type_conformity(listener, QtActivityListener):
            QApplication.instance().removeEventFilter(listener)
            listener.activityMethod = None
            listener.deleteLater()
            success = True

        return success

    @staticmethod
    def stop_listen_touch(widget):
        """
            method used for stop receiving the gestures of a widget

                return:
                    bool (False if the widget was not listened)
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget) and getattr(widget, "sennaTouchListener", None) is not None:
            widget.removeEventFilter(widget.sennaTouchListener)
            widget.sennaTouchListener.cancel_touch()
            widget.sennaTouchListener.deleteLater()
            widget.sennaTouchListener = None
            success = True

        return success

    @staticmethod
    def create_scroll_area(parentWidget):
        """
            method used for create an area whose content can be higher than itself: the finger or the wheel of the mouse scrolls it
            (the elements are put in get_scroll_content)

                return:
                    QScrollArea (None if the area can not be created)
        """
        area = None

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(parentWidget):
            area = QScrollArea(parentWidget)
            area.setFrameShape(QFrame.Shape.NoFrame)
            area.setWidgetResizable(True)
            # the bars would take the place of the elements
            area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
            area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
            area.setWidget(QtDrawnWidget())
            # the background of the window stays visible
            area.viewport().setAutoFillBackground(False)
            area.widget().setAutoFillBackground(False)
            QtTool.enable_touch_scroll(area.viewport())

        return area

    @staticmethod
    def get_scroll_content(area):
        """
            method used for get the widget which moves in a scroll area

                return:
                    QtDrawnWidget (None if the value is not a scroll area)
        """
        content = None

        if QtTool.is_window_thread() and QtTool.check_attribute_type_conformity(area, QScrollArea):
            content = area.widget()

        return content

    @staticmethod
    def set_scroll_height(area, height):
        """
            method used for choose the height of the content of a scroll area, never lower than the area

                return:
                    bool
        """
        success = False
        content = QtTool.get_scroll_content(area)

        if content is not None and QtTool.check_number_conformity(height) and 0 <= height <= MAX_GRAPHIC_SIZE:
            content.setMinimumHeight(round(height))
            success = True

        return success

    @staticmethod
    def scroll_to_top(area):
        """
            method used for show the beginning of a scroll area

                return:
                    bool
        """
        success = False

        if QtTool.get_scroll_content(area) is not None:
            # stop: the content can still be moving after the finger
            QScroller.scroller(area.viewport()).stop()
            area.verticalScrollBar().setValue(0)
            success = True

        return success

    @staticmethod
    def enable_touch_scroll(widget):
        """
            method used for scroll the content of a scroll area with the finger, like on a phone

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget):
            # left button: the finger and the mouse can both scroll
            QScroller.grabGesture(widget, QScroller.ScrollerGestureType.LeftMouseButtonGesture)
            # by default, Qt waits before giving the touch to the element under the finger: a button or a slider would react late
            scroller = QScroller.scroller(widget)
            properties = scroller.scrollerProperties()
            properties.setScrollMetric(QScrollerProperties.ScrollMetric.MousePressEventDelay, 0.0)
            scroller.setScrollerProperties(properties)
            success = QScroller.hasScroller(widget)

        return success

    @staticmethod
    def stop_touch_scroll(widget):
        """
            method used for stop the movement of the scroll areas which contain a widget: the finger on the screen does not scroll them anymore
            (they can be scrolled again at the next touch)

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget):
            parent = widget.parentWidget()

            while parent is not None:
                if QScroller.hasScroller(parent):
                    QScroller.scroller(parent).stop()

                parent = parent.parentWidget()

            success = True

        return success

    @staticmethod
    def keep_touch(widget):
        """
            method used for keep the finger on a listened widget: a movement which begins on it never scrolls the window
            (example: a wheel of colors, where the finger goes in all the directions)

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget):
            widget.sennaKeepsTouch = True
            success = True

        return success

    """distant window methods"""
    @staticmethod
    def listen_drawing(window):
        """
            method used for follow the changes of a window without screen: draw_window_changes gives them
            (Qt does not draw the window itself anymore: do not use it for a window shown on a real screen)

                return:
                    QtDrawingListener (None if the value is not a window)
        """
        listener = None

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(window) and window.isWindow():
            listener = QtDrawingListener(window)

        return listener

    @staticmethod
    def stop_listen_drawing(listener):
        """
            method used for stop following the changes of a window

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_attribute_type_conformity(listener, QtDrawingListener):
            QApplication.instance().removeEventFilter(listener)
            success = True

        return success

    @staticmethod
    def draw_window_changes(listener, squareSize: int = WEB_SQUARE_SIZE):
        """
            method used for draw in the picture of the listener the places of the window which changed since the last call
            (the picture is compared by squares: a place drawn again with the same colors is not given)

                return:
                    list of tuple (left, top, width, height), in points of the picture (all the picture the first time, or if the size of the window changed)
        """
        areas = []

        if QtTool.is_window_thread() and QtTool.check_attribute_type_conformity(listener, QtDrawingListener) and QtTool.check_widget_conformity(listener.window):
            window = listener.window
            ratio = window.devicePixelRatioF()
            size = window.size() * ratio
            pictureIsNew = listener.picture.size() != size

            if pictureIsNew:
                listener.picture = QImage(size, QImage.Format.Format_RGB32)
                listener.picture.setDevicePixelRatio(ratio)
                listener.changedRegion = QRegion(window.rect())

            region = listener.changedRegion.intersected(QRegion(window.rect()))
            listener.changedRegion = QRegion()

            if region.isEmpty() == False:
                place = region.boundingRect()
                left, top = round(place.x() * ratio), round(place.y() * ratio)
                area = (left, top, min(round(place.width() * ratio), size.width() - left), min(round(place.height() * ratio), size.height() - top))
                lastPicture = listener.picture.copy(*area)
                listener.isDrawing = True

                try:
                    window.render(listener.picture, place.topLeft(), region)
                finally:
                    listener.isDrawing = False

                if pictureIsNew:
                    areas = [area]
                else:
                    areas = [(left + changedArea[0], top + changedArea[1]) + changedArea[2:] for changedArea in QtTool.get_changed_areas(listener.picture.copy(*area), lastPicture, squareSize)]

        return areas

    @staticmethod
    def get_picture_size(picture):
        """
            method used for get the size of a picture, in points of the screen

                return:
                    tuple ((width, height), (0, 0) if the value is not a picture)
        """
        size = (0, 0)

        if QtTool.is_qt_installed() and QtTool.check_attribute_type_conformity(picture, QImage):
            size = (picture.width(), picture.height())

        return size

    @staticmethod
    def get_changed_areas(picture, lastPicture, squareSize: int = WEB_SQUARE_SIZE):
        """
            method used for compare two pictures of the same size, by squares

                return:
                    list of tuple (left, top, width, height) ([] if the pictures are the same, or if they can not be compared)
        """
        areas = []
        width, height = QtTool.get_picture_size(picture)

        if QtTool.get_picture_size(lastPicture) == (width, height) and QtTool.check_attribute_type_conformity(squareSize, int) and squareSize > 0:
            for top in range(0, height, squareSize):
                bandHeight = min(squareSize, height - top)
                columns = []

                # the whole band first: most of the time, nothing changed in it
                if picture.copy(0, top, width, bandHeight) != lastPicture.copy(0, top, width, bandHeight):
                    for left in range(0, width, squareSize):
                        square = (left, top, min(squareSize, width - left), bandHeight)

                        if picture.copy(*square) != lastPicture.copy(*square):
                            columns.append(left)

                if columns != []:
                    left, right = columns[0], min(columns[-1] + squareSize, width)

                    # same columns as the band above: only one area
                    if areas != [] and (areas[-1][0], areas[-1][2]) == (left, right - left) and areas[-1][1] + areas[-1][3] == top:
                        areas[-1] = (left, areas[-1][1], right - left, areas[-1][3] + bandHeight)
                    else:
                        areas.append((left, top, right - left, bandHeight))

        return areas

    @staticmethod
    def compress_picture(picture, area: tuple, quality: int = WEB_PICTURE_QUALITY):
        """
            method used for transform a part of a picture in the format jpg
            (quality: from 0 to 100)

                return:
                    bytes (b"" if a value is not conform)
        """
        data = b""

        if QtTool.get_picture_size(picture) != (0, 0) and QtTool.check_area_conformity(area) and QtTool.check_attribute_type_conformity(quality, int) and 0 <= quality <= 100:
            content = QByteArray()
            buffer = QBuffer(content)
            buffer.open(QIODevice.OpenModeFlag.WriteOnly)

            if picture.copy(*[int(value) for value in area]).save(buffer, "JPG", quality):
                data = content.data()

        return data

    @staticmethod
    def resize_widget(widget, width, height):
        """
            method used for change the size of a window

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(widget) and QtTool.check_size_conformity(width) and QtTool.check_size_conformity(height):
            widget.resize(round(width), round(height))
            success = True

        return success

    @staticmethod
    def give_touch(window, gesture: str, point: tuple):
        """
            method used for give to a window the touch of a finger which is on another screen
            (gesture: TOUCH_PRESS, TOUCH_DRAG, TOUCH_RELEASE, or TOUCH_CANCEL if the finger is used for something else; point: (x, y) in the window)

                return:
                    bool (False if a value is not conform)
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(window) and window.windowHandle() is not None:
            if gesture in (TOUCH_PRESS, TOUCH_DRAG, TOUCH_RELEASE, TOUCH_CANCEL) and TouchTool.check_point_conformity(point):
                eventType, button, pressedButton = {
                    TOUCH_PRESS: (QEvent.Type.MouseButtonPress, Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton),
                    TOUCH_DRAG: (QEvent.Type.MouseMove, Qt.MouseButton.NoButton, Qt.MouseButton.LeftButton),
                    TOUCH_RELEASE: (QEvent.Type.MouseButtonRelease, Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton),
                    TOUCH_CANCEL: (QEvent.Type.MouseButtonRelease, Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton)
                }[gesture]
                place = QPointF(*point)

                # very far from the window, as Qt does: no element is touched, see end_touch of the listener
                if gesture == TOUCH_CANCEL:
                    place = QPointF(-10 * MAX_GRAPHIC_SIZE, -10 * MAX_GRAPHIC_SIZE)

                event = QMouseEvent(eventType, place, place, button, pressedButton, Qt.KeyboardModifier.NoModifier)
                # the scroll of the page uses this time for know the speed of the finger
                event.setTimestamp(int(time.monotonic() * 1000))
                QApplication.sendEvent(window.windowHandle(), event)
                success = True

        return success

    @staticmethod
    def give_wheel(window, movement, point: tuple):
        """
            method used for give to a window the wheel of a mouse which is on another screen: what is under the mouse is scrolled
            (movement: in pixels, positive for go down; point: (x, y) of the mouse in the window)

                return:
                    bool (False if a value is not conform, or if nothing can be scrolled there)
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(window) and QtTool.check_number_conformity(movement) and TouchTool.check_point_conformity(point):
            widget = window.childAt(round(point[0]), round(point[1]))

            # the nearest scroll area under the mouse which has something to show
            while widget is not None and success == False:
                if isinstance(widget, QScrollArea) and widget.verticalScrollBar().maximum() > 0:
                    QScroller.scroller(widget.viewport()).stop()
                    widget.verticalScrollBar().setValue(widget.verticalScrollBar().value() + round(movement))
                    success = True

                widget = widget.parentWidget()

        return success

    @staticmethod
    def get_kept_areas(window):
        """
            method used for get the places of a window which keep the finger, see keep_touch: a browser must not scroll its page from them

                return:
                    list ([left, top, width, height] of each one, in the window)
        """
        areas = []

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(window):
            for widget in window.findChildren(QWidget):
                if getattr(widget, "sennaKeepsTouch", False) and widget.isVisible() and widget.isEnabled():
                    place = widget.mapTo(window, QPoint(0, 0))
                    areas.append([place.x(), place.y(), widget.width(), widget.height()])

        return areas

    @staticmethod
    def get_text_fields(window):
        """
            method used for get the fields of a window where the user can write

                return:
                    list of QLineEdit
        """
        fields = []

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(window):
            fields = [field for field in window.findChildren(QLineEdit) if field.isVisible() and field.isEnabled()]

        return fields

    @staticmethod
    def is_field_reachable(window, field):
        """
            method used for know if the user sees a field: it is not scrolled out of the window, and nothing is above it

                return:
                    bool
        """
        isReachable = False

        if field in QtTool.get_text_fields(window):
            widget = window.childAt(field.mapTo(window, field.rect().center()))
            isReachable = widget is not None and (widget is field or field.isAncestorOf(widget))

        return isReachable

    @staticmethod
    def describe_text_field(window, field):
        """
            method used for get the place and the text of a field, a hidden text (example: a password) is never given

                return:
                    dict ({} if a value is not conform)
        """
        description = {}

        if field in QtTool.get_text_fields(window):
            place = field.mapTo(window, QPoint(0, 0))
            isHidden = field.echoMode() != QLineEdit.EchoMode.Normal
            description = {
                "area": [place.x(), place.y(), field.width(), field.height()],
                "isHidden": isHidden,
                "isEmpty": field.text() == "",
                "text": "" if isHidden else field.text()
            }

        return description

    @staticmethod
    def write_text_field(field, text: str):
        """
            method used for write in a field like the user does: the changeMethod is called

                return:
                    bool
        """
        success = False

        if QtTool.is_window_thread() and QtTool.check_widget_conformity(field) and QtTool.check_attribute_type_conformity(field, QLineEdit) and QtTool.check_attribute_type_conformity(text, str):
            text = text[:field.maxLength()]

            if field.isEnabled() and field.text() != text:
                field.setText(text)
                field.textEdited.emit(field.text())

            success = field.isEnabled()

        return success

    """draw methods"""
    @staticmethod
    def draw_rectangle(painter, area: tuple, color: str, secondColor: str = "", radius=0, opacity=100, borderColor: str = "", borderWidth=1, isHorizontal: bool = False):
        """
            method used for draw a full rectangle
                - secondColor: the color changes softly from color (top) to secondColor (bottom)
                - radius: size of the rounded corners
                - isHorizontal: the color changes from the left to the right

                return:
                    bool
        """
        success = False
        firstQtColor = QtTool.get_color(color, opacity)
        secondQtColor = QtTool.get_color(secondColor if secondColor != "" else color, opacity)
        borderQtColor = QtTool.get_color(borderColor if borderColor != "" else color, opacity)

        if QtTool.check_painter_conformity(painter) and QtTool.check_area_conformity(area) and None not in (firstQtColor, secondQtColor, borderQtColor):
            if QtTool.check_number_conformity(radius) and radius >= 0 and QtTool.check_size_conformity(borderWidth):
                rectangle = QRectF(*area)
                gradient = QLinearGradient(rectangle.topLeft(), rectangle.topRight() if isHorizontal else rectangle.bottomLeft())
                gradient.setColorAt(0, firstQtColor)
                gradient.setColorAt(1, secondQtColor)

                painter.save()
                painter.setBrush(gradient)
                painter.setPen(Qt.PenStyle.NoPen)

                if borderColor != "":
                    painter.setPen(QPen(borderQtColor, borderWidth))
                    # half of the line is outside of a rectangle: without it, the border would be cut
                    rectangle.adjust(borderWidth / 2, borderWidth / 2, -borderWidth / 2, -borderWidth / 2)

                painter.drawRoundedRect(rectangle, radius, radius)
                painter.restore()
                success = True

        return success

    @staticmethod
    def draw_border(painter, area: tuple, color: str, width=1, radius=0, opacity=100):
        """
            method used for draw only the border of a rectangle, its center stays empty

                return:
                    bool
        """
        success = False
        borderColor = QtTool.get_color(color, opacity)

        if QtTool.check_painter_conformity(painter) and QtTool.check_area_conformity(area) and borderColor is not None:
            if QtTool.check_size_conformity(width) and QtTool.check_number_conformity(radius) and radius >= 0:
                painter.save()
                painter.setBrush(Qt.BrushStyle.NoBrush)
                painter.setPen(QPen(borderColor, width))
                # half of the line is outside of a rectangle: without it, the border would be cut
                painter.drawRoundedRect(QRectF(*area).adjusted(width / 2, width / 2, -width / 2, -width / 2), radius, radius)
                painter.restore()
                success = True

        return success

    @staticmethod
    def draw_shadow(painter, area: tuple, radius=0, size=10):
        """
            method used for draw a soft shadow around an area, before drawing the area
            (it is heavy: draw it in a picture, see create_picture)

                return:
                    bool
        """
        success = False

        if QtTool.check_painter_conformity(painter) and QtTool.check_area_conformity(area) and QtTool.check_number_conformity(radius) and radius >= 0 and QtTool.check_size_conformity(size):
            painter.save()
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QtTool.get_color("#000000", GRAPHIC_SHADOW_OPACITY))

            # several transparent rectangles, from the biggest to the smallest: the center is darker
            for margin in range(math.ceil(size), 0, -2):
                painter.drawRoundedRect(QRectF(*area).adjusted(-margin / 2, -margin / 4, margin / 2, margin), radius + margin / 2, radius + margin / 2)

            painter.restore()
            success = True

        return success

    @staticmethod
    def draw_light(painter, area: tuple, color: str, opacity=25, radius=0):
        """
            method used for draw a light in the center of an area, it disappears softly before the borders

                return:
                    bool
        """
        success = False
        lightColor = QtTool.get_color(color, opacity)
        endColor = QtTool.get_color(color, 0)

        if QtTool.check_painter_conformity(painter) and QtTool.check_area_conformity(area) and lightColor is not None and QtTool.check_number_conformity(radius) and radius >= 0:
            rectangle = QRectF(*area)
            gradient = QRadialGradient(rectangle.center(), max(1, area[2] / 2, area[3] / 2))
            gradient.setColorAt(0, lightColor)
            gradient.setColorAt(1, endColor)

            painter.save()
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(gradient)
            painter.drawRoundedRect(rectangle, radius, radius)
            painter.restore()
            success = True

        return success

    @staticmethod
    def draw_text(painter, area: tuple, text: str, color: str, size=14, families: list = None, isBold: bool = False, alignment: str = "left", opacity=100):
        """
            method used for draw a text on one line, in the middle of the height of an area: a too long text ends with "..."
            (alignment: left, center or right)

                return:
                    bool
        """
        success = False
        font = QtTool.get_font(size, families, isBold)
        textColor = QtTool.get_color(color, opacity)

        if QtTool.check_painter_conformity(painter) and QtTool.check_area_conformity(area) and font is not None and textColor is not None:
            if QtTool.check_attribute_type_conformity(text, str) and alignment in GRAPHIC_ALIGNMENTS:
                qtAlignments = {"left": Qt.AlignmentFlag.AlignLeft, "center": Qt.AlignmentFlag.AlignHCenter, "right": Qt.AlignmentFlag.AlignRight}
                visibleText = QFontMetricsF(font).elidedText(" ".join(text.splitlines()), Qt.TextElideMode.ElideRight, area[2])

                painter.save()
                painter.setFont(font)
                painter.setPen(textColor)
                painter.drawText(QRectF(*area), qtAlignments[alignment] | Qt.AlignmentFlag.AlignVCenter | Qt.TextFlag.TextSingleLine, visibleText)
                painter.restore()
                success = True

        return success

    @staticmethod
    def draw_line(painter, points: list, color: str, width=1, opacity=100):
        """
            method used for draw a line which goes through several points: [(x, y), (x, y)...]

                return:
                    bool
        """
        success = False
        lineColor = QtTool.get_color(color, opacity)

        if QtTool.check_painter_conformity(painter) and lineColor is not None and QtTool.check_size_conformity(width):
            if QtTool.check_attribute_type_conformity(points, (list, tuple)) and len(points) >= 2 and all(TouchTool.check_point_conformity(point) for point in points):
                painter.save()
                painter.setBrush(Qt.BrushStyle.NoBrush)
                painter.setPen(QPen(lineColor, width, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
                painter.drawPolyline(QPolygonF([QPointF(*point) for point in points]))
                painter.restore()
                success = True

        return success

    @staticmethod
    def draw_polygon(painter, points: list, color: str, opacity=100):
        """
            method used for fill the area between several points: [(x, y), (x, y)...]

                return:
                    bool
        """
        success = False
        areaColor = QtTool.get_color(color, opacity)

        if QtTool.check_painter_conformity(painter) and areaColor is not None:
            if QtTool.check_attribute_type_conformity(points, (list, tuple)) and len(points) >= 3 and all(TouchTool.check_point_conformity(point) for point in points):
                painter.save()
                painter.setPen(Qt.PenStyle.NoPen)
                painter.setBrush(areaColor)
                painter.drawPolygon(QPolygonF([QPointF(*point) for point in points]))
                painter.restore()
                success = True

        return success

    @staticmethod
    def draw_circle(painter, center: tuple, radius, color: str, opacity=100):
        """
            method used for draw a full circle

                return:
                    bool
        """
        success = False
        circleColor = QtTool.get_color(color, opacity)

        if QtTool.check_painter_conformity(painter) and circleColor is not None and TouchTool.check_point_conformity(center) and QtTool.check_size_conformity(radius):
            painter.save()
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(circleColor)
            painter.drawEllipse(QPointF(*center), radius, radius)
            painter.restore()
            success = True

        return success

    @staticmethod
    def draw_color_wheel(painter, center: tuple, radius):
        """
            method used for draw a circle with all the colors: red on the right, then yellow, green, cyan, blue and pink in the direction opposite to a clock
            (pure colors on the border, white in the center; it is heavy: draw it in a picture, see create_picture)

                return:
                    bool
        """
        success = False

        if QtTool.check_painter_conformity(painter) and TouchTool.check_point_conformity(center) and QtTool.check_size_conformity(radius):
            centerPoint = QPointF(*center)
            colors = QConicalGradient(centerPoint, 0)

            # Qt mixes the colors between two places: the 6 main colors are enough, the last place is the first one
            for number in range(7):
                colors.setColorAt(number / 6, QColor.fromHsvF(number % 6 / 6, 1, 1))

            white = QRadialGradient(centerPoint, radius)
            white.setColorAt(0, QtTool.get_color("#ffffff", 100))
            white.setColorAt(1, QtTool.get_color("#ffffff", 0))

            painter.save()
            painter.setPen(Qt.PenStyle.NoPen)

            for brush in [colors, white]:
                painter.setBrush(brush)
                painter.drawEllipse(centerPoint, radius, radius)

            painter.restore()
            success = True

        return success

    @staticmethod
    def draw_arc(painter, area: tuple, color: str, percentage=100, width=10, angle=GRAPHIC_GAUGE_ANGLE, opacity=100):
        """
            method used for draw the line of a round gauge, open at the bottom
                - percentage: part of the line which is drawn, from the left
                - angle: size of the complete line in degrees (360: complete circle)

                return:
                    bool
        """
        success = False
        arcColor = QtTool.get_color(color, opacity)

        if QtTool.check_painter_conformity(painter) and QtTool.check_area_conformity(area) and arcColor is not None and QtTool.check_size_conformity(width):
            if QtTool.check_opacity_conformity(percentage) and QtTool.check_size_conformity(angle) and angle <= GRAPHIC_FULL_CIRCLE:
                # the line stays inside of the area, and the gauge stays round in a rectangle
                size = max(0, min(area[2], area[3]) - width)
                circle = QRectF(area[0] + (area[2] - size) / 2, area[1] + (area[3] - size) / 2, size, size)
                # Qt: 0 degree on the right, it turns to the left, and its unit is 1/16 of a degree
                startAngle = 90 + angle / 2

                painter.save()
                painter.setBrush(Qt.BrushStyle.NoBrush)
                painter.setPen(QPen(arcColor, width, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap))

                # a round line of 0 degree would still draw a point
                if percentage > 0:
                    painter.drawArc(circle, round(startAngle * 16), round(-angle * percentage / 100 * 16))

                painter.restore()
                success = True

        return success

    """picture methods"""
    @staticmethod
    def get_pixel_ratio(painter):
        """
            method used for get the precision of the screen where a painter draws: 2 for a very precise screen, see create_picture

                return:
                    float (1.0 if the painter can not draw)
        """
        pixelRatio = 1.0

        if QtTool.check_painter_conformity(painter):
            pixelRatio = painter.device().devicePixelRatioF()

        return pixelRatio

    @staticmethod
    def create_picture(width, height, drawMethod, pixelRatio=1):
        """
            method used for draw in memory: a heavy drawing is done one time, then draw_picture shows it quickly
            (pixelRatio: 2 for a very precise screen; drawMethod receives (painter, width, height))

                return:
                    QPixmap (None if the picture can not be created or if the drawMethod raised an error)
        """
        picture = None

        if QtTool.is_window_thread() and callable(drawMethod) and all(QtTool.check_size_conformity(value) for value in (width, height, pixelRatio)):
            newPicture = QPixmap(math.ceil(width * pixelRatio), math.ceil(height * pixelRatio))

            # a too big picture is empty: there is not enough memory
            if newPicture.isNull() == False:
                newPicture.setDevicePixelRatio(pixelRatio)
                newPicture.fill(Qt.GlobalColor.transparent)
                painter = QPainter(newPicture)
                painter.setRenderHint(QPainter.RenderHint.Antialiasing)

                if QtTool.execute_method(drawMethod, painter, width, height):
                    picture = newPicture

                painter.end()

        return picture

    @staticmethod
    def load_picture(filePath: str):
        """
            method used for read a picture in a file (.png, .jpg...)

                return:
                    QPixmap (None if the file is not found or is not a picture)
        """
        picture = None

        if QtTool.is_window_thread() and QtTool.check_attribute_type_conformity(filePath, str) and os.path.isfile(filePath):
            newPicture = QPixmap(filePath)

            if newPicture.isNull() == False:
                picture = newPicture

        return picture

    @staticmethod
    def read_picture(data: bytes):
        """
            method used for read a picture received from another program (.png, .jpg...)

                return:
                    QPixmap (None if the data is not a picture)
        """
        picture = None

        if QtTool.is_window_thread() and QtTool.check_attribute_type_conformity(data, bytes):
            newPicture = QPixmap()

            if newPicture.loadFromData(data):
                picture = newPicture

        return picture

    @staticmethod
    def load_vector_picture(filePath: str, color: str):
        """
            method used for read a vector picture (.svg) in a file: it stays precise with all the sizes
            (color: it replaces "currentColor" in the file, the color of the lines of the icons)

                return:
                    QSvgRenderer (None if the file is not a vector picture, or if this part of Qt is not installed)
        """
        picture = None

        if QT_SVG_IS_INSTALLED and QtTool.is_window_thread() and QtTool.check_attribute_type_conformity(filePath, str) and os.path.isfile(filePath) and QtTool.check_color_conformity(color):
            try:
                with open(filePath, encoding=BYTES_ENCODING) as openedFile:
                    content = openedFile.read().replace("currentColor", color)

                newPicture = QSvgRenderer(QByteArray(content.encode(BYTES_ENCODING)))

                if newPicture.isValid():
                    picture = newPicture
            except (OSError, UnicodeError):
                # file which can not be read: as a file which is not a picture
                picture = None

        return picture

    @staticmethod
    def draw_vector_picture(painter, area: tuple, picture, opacity=100):
        """
            method used for draw a picture given by load_vector_picture, stretched to the size of the area

                return:
                    bool
        """
        success = False

        if QT_SVG_IS_INSTALLED and QtTool.check_painter_conformity(painter) and QtTool.check_area_conformity(area) and QtTool.check_opacity_conformity(opacity):
            if QtTool.check_attribute_type_conformity(picture, QSvgRenderer):
                painter.save()
                painter.setOpacity(opacity / 100)
                picture.render(painter, QRectF(*area))
                painter.restore()
                success = True

        return success

    @staticmethod
    def draw_picture(painter, area: tuple, picture, opacity=100):
        """
            method used for draw a picture given by create_picture or load_picture, stretched to the size of the area

                return:
                    bool
        """
        success = False

        if QtTool.check_painter_conformity(painter) and QtTool.check_area_conformity(area) and QtTool.check_opacity_conformity(opacity):
            if QtTool.check_attribute_type_conformity(picture, QPixmap) and picture.isNull() == False:
                painter.save()
                painter.setOpacity(opacity / 100)
                painter.drawPixmap(QRectF(*area), picture, QRectF(picture.rect()))
                painter.restore()
                success = True

        return success
