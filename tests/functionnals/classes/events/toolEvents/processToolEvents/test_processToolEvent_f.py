"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.processToolEvents.processToolEvent import *
from classes.tools.processTools.processTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_processToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessToolEvent
    target = ToolTarget(ProcessTool)
