"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolTimeToLiveResetted
    target = ToolTarget()
