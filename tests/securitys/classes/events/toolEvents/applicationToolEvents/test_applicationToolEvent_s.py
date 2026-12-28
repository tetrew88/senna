"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.applicationToolEvents.applicationToolEvent import *
from classes.tools.applicationTools.applicationTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationToolEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationToolEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationToolEvent
    target = ToolTarget(ApplicationTool)
