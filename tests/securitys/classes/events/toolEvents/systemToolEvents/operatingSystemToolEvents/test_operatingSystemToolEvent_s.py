"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.operatingSystemToolEvents.operatingSystemToolEvent import *
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemToolEvent
    target = ToolTarget(OperatingSystemTool)
