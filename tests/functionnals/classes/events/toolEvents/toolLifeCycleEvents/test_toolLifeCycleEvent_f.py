"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolLifeCycleEvent
    target = ToolTarget()
