"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeTimeToLiveResetted
    target = ChildModeTarget()
