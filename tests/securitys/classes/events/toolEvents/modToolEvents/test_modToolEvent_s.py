"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.modToolEvents.modToolEvent import *
from classes.tools.modTools.modTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_modToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModToolEvent
    target = ToolTarget(ModTool)
