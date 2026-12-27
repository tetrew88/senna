"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolTimeToLiveResetted
    target = ToolTarget()
