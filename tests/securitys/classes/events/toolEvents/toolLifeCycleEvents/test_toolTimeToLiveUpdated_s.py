"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolTimeToLiveUpdated
    target = ToolTarget()
