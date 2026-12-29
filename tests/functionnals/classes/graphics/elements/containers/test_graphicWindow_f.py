"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.graphicWindow import *
from tests.commons.commonElementTests_f import *

class Test_graphicWindow_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the GraphicWindow

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                screens
                scroll with the finger
                slider in a scrolled window
                window
                thread
    """

    coreClass = GraphicWindow
    values = {"windowTitle": "House", "windowWidth": 300, "windowHeight": 200, "windowIsFullScreen": False}

    def test_scenario_screens(self):
        self.instance.update({"containerColumns": 3, "containerColumnWidth": GRAPHIC_COLUMN_WIDTH, "containerRowHeight": GRAPHIC_ROW_HEIGHT})
        cards = [GraphicElement.get_element_class("Card")(elementName=str(number), cardTitle="card", containerColumns=1, readOnly=False) for number in range(6)]
        fields = [GraphicElement.get_element_class("TextInput")(elementName=f"field{number}", readOnly=False) for number in range(6)]

        for card, field in zip(cards, fields):
            assert card.add_element(field) == True
            assert self.instance.add_element(card) == True

        self.instance.open()
        window = self.instance.get_widget()

        # phone, small screen of a Raspberry Pi, tablet, computer, 4K: (width, height, columns, the content is higher than the window)
        for width, height, columnsCount, isScrolled in [(390, 844, 1, True), (800, 480, 3, False), (600, 1024, 2, False), (1280, 800, 3, False), (3840, 2160, 3, False)]:
            window.resize(width, height)
            QtTool.refresh_application()
            content = self.instance.get_content_widget()
            areas = [card.get_widget().geometry() for card in cards]
            assert len({area.x() for area in areas}) == columnsCount
            assert (content.height() > height) == isScrolled
            assert content.width() == width

            # nothing goes out of the content, and nothing is on another card
            assert all(content.rect().contains(area) for area in areas)
            assert any(first.intersects(second) for first in areas for second in areas if first is not second) == False
            assert all(card.get_widget().rect().contains(field.get_widget().geometry()) and field.get_widget().height() >= 30 for card, field in zip(cards, fields))

    def test_scenario_scroll_with_the_finger(self):
        received = []
        self.instance.update({"containerColumns": 1})

        for number in range(6):
            button = GraphicElement.get_element_class("Button")(elementName=str(number), readOnly=False)
            button.set_change_method(received.append)
            self.instance.add_element(button)

        self.instance.open()
        QtTool.refresh_application()
        content = self.instance.get_content_widget()
        assert content.height() > self.instance.get_widget().height()

        # a movement on a button scrolls the content and does not touch the button (the events are given to the window, like a real finger)
        screen = self.instance.get_widget().windowHandle()
        assert QTest.qWaitForWindowExposed(screen) == True
        point = self.instance.get_element("0").get_widget().rect().center()
        QTest.mousePress(screen, Qt.MouseButton.LeftButton, pos=point)

        # the finger stays on the screen until the content follows it: on a slow computer, a too fast movement would be seen as only one point
        distance = 0

        while content.y() == 0 and distance < 1000:
            distance += 5
            QTest.mouseMove(screen, QPoint(point.x(), point.y() - distance))
            QTest.qWait(20)

        assert content.y() < 0
        QTest.mouseRelease(screen, Qt.MouseButton.LeftButton, pos=QPoint(point.x(), point.y() - distance))
        assert received == []

    def test_scenario_slider_in_a_scrolled_window(self):
        slider = GraphicElement.get_element_class("Slider")(elementName="slider", elementRows=6, readOnly=False)
        self.instance.update({"containerColumns": 1})
        self.instance.add_element(slider)
        self.instance.open()
        QtTool.refresh_application()
        content = self.instance.get_content_widget()
        assert content.height() > self.instance.get_widget().height()

        # a horizontal movement moves the slider and does not scroll the content
        screen = self.instance.get_widget().windowHandle()
        assert QTest.qWaitForWindowExposed(screen) == True
        QTest.mousePress(screen, Qt.MouseButton.LeftButton, pos=QPoint(50, 100))

        for left in range(55, 250, 5):
            QTest.mouseMove(screen, QPoint(left, 100), 5)

        QTest.mouseRelease(screen, Qt.MouseButton.LeftButton, pos=QPoint(250, 100))
        assert slider.sliderValue > 80
        assert content.y() == 0

    def test_scenario_window(self):
        # a window is only shown by open
        widget = self.instance.create_widget()
        self.instance.windowTitle = "Other"
        assert widget.isVisible() == False
        assert self.instance.open() == True
        assert self.instance.get_widget().windowTitle() == "Other"

    def test_scenario_thread(self):
        label = GraphicElement.get_element_class("Label")(elementName="label", displayText="1", readOnly=False)
        self.instance.add_element(label)
        self.instance.open()
        before = self.instance.get_widget().grab().toImage()
        thread = threading.Thread(target=lambda: label.update({"displayText": "888"}))
        thread.start()
        thread.join()
        assert self.wait_for(lambda: self.instance.get_widget().grab().toImage() != before) == True
