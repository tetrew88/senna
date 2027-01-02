"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeCloned
    target = ChildModeTarget()
