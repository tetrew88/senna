"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.buttons.taskBarButton import *
from tests.commons.commonElementTests_f import *

class Test_taskBarButton_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the TaskBarButton

            heritage:
                CommonElementTests_f
    """

    coreClass = TaskBarButton
    values = {"buttonTileColor": "good", "buttonBadge": "3", "buttonIsRunning": True, "buttonSide": "bottom", "buttonIcon": "A"}
