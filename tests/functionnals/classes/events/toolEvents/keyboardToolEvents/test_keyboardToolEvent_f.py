"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.keyboardToolEvents.keyboardToolEvent import *
from classes.tools.keyboardTools.keyboardTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_keyboardToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the KeyboardToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = KeyboardToolEvent
    target = ToolTarget(KeyboardTool)
