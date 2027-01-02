"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeTimeToLiveUpdated
    target = ChildModeTarget()
