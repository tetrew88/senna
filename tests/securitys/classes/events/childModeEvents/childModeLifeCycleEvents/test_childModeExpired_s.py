"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeExpired
    target = ChildModeTarget()
