"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeTimeToLiveUpdated
    target = ChildModeTarget()
