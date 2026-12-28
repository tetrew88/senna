"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.modToolEvents.modToolEvent import *
from classes.tools.modTools.modTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_modToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModToolEvent
    target = ToolTarget(ModTool)
