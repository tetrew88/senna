"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.systemToolEvents.operatingSystemToolEvents.operatingSystemToolEvent import *
from classes.tools.systemTools.systemComponentTools.operatingSystemTools.operatingSystemTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_operatingSystemToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the OperatingSystemToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = OperatingSystemToolEvent
    target = ToolTarget(OperatingSystemTool)
