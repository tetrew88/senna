"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeTimeToLiveResetted
    target = ChildModeTarget()
