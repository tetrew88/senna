"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.applicationToolEvents.applicationToolEvent import *
from classes.tools.applicationTools.applicationTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationToolEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationToolEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationToolEvent
    target = ToolTarget(ApplicationTool)
