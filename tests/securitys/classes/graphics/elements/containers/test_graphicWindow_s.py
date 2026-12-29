"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.graphicWindow import *
from tests.commons.commonElementTests_s import *

class Test_graphicWindow_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the GraphicWindow

            heritage:
                CommonElementTests_s
    """

    coreClass = GraphicWindow
    values = {"windowTitle": "House", "windowWidth": 300, "windowHeight": 200, "windowIsFullScreen": False}
