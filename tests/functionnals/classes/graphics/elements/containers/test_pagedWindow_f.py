"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.pagedWindow import *
from tests.commons.commonElementTests_f import *

class Test_pagedWindow_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the PagedWindow

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                window
                real finger
    """

    coreClass = PagedWindow
    values = {"windowPages": [{"name": "first", "icon": "A", "elements": []}, {"name": "second", "icon": "", "elements": []}], "windowPage": "first", "sideBarIsVisible": True}

    def test_scenario_window(self):
        # a window is only shown by open
        widget = self.instance.create_widget()
        assert widget.isVisible() == False
        assert self.instance.open() == True

    def test_scenario_real_finger(self):
        window = self.coreClass(elementName="window", windowWidth=600, windowHeight=400, readOnly=False)

        for name in ["home", "settings"]:
            window.add_page(name, name[0])
            window.add_page_element(name, GraphicElement.get_element_class("Label")(elementName=f"{name}Label", displayText=name, readOnly=False))

        window.open()
        QtTool.refresh_application()
        QTest.mouseClick(window._sideBar.get_elements()["settings"].get_widget(), Qt.MouseButton.LeftButton)
        assert window.windowPage == "settings"
        QTest.mouseClick(window._sideBar.get_elements()[GRAPHIC_MENU_NAME].get_widget(), Qt.MouseButton.LeftButton)
        assert window.sideBarIsVisible == False

        # the choices come back in another window
        received = self.coreClass.__init_from_json__(window.to_json())
        assert (received.windowPage, received.sideBarIsVisible) == ("settings", False)
        assert [element.elementIsVisible for element in received.get_elements().values()] == [False, True]

        QTest.mouseClick(window._sideBarHandle.get_widget(), Qt.MouseButton.LeftButton)
        assert window.sideBarIsVisible == True

        # a turned phone: the bar takes the new height
        window.get_widget().resize(300, 640)
        QtTool.refresh_application()
        assert window._sideBar.get_widget().height() > 500

        # a very big screen: the bar is bigger too
        barWidth = window._sideBar.get_widget().width()
        window.get_widget().resize(3840, 2160)
        QtTool.refresh_application()
        assert window._sideBar.get_widget().width() > barWidth
        window.remove_widget()
