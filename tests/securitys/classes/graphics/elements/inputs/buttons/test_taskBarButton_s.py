"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.taskBarButton import *
from tests.commons.commonElementTests_s import *

class Test_taskBarButton_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the TaskBarButton

            heritage:
                CommonElementTests_s
    """

    coreClass = TaskBarButton
    values = {"buttonTileColor": "good", "buttonBadge": "3", "buttonIsRunning": True, "buttonSide": "bottom", "buttonIcon": "A"}
