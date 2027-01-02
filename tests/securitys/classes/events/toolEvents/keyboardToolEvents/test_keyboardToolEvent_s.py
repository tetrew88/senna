"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.keyboardToolEvents.keyboardToolEvent import *
from classes.tools.keyboardTools.keyboardTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_keyboardToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the KeyboardToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = KeyboardToolEvent
    target = ToolTarget(KeyboardTool)
