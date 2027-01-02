"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeAccessEvents.childModeInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeInspected
    target = ChildModeTarget()
