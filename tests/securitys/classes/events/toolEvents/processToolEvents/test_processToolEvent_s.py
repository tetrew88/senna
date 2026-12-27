"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.processToolEvents.processToolEvent import *
from classes.tools.processTools.processTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_processToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessToolEvent
    target = ToolTarget(ProcessTool)
