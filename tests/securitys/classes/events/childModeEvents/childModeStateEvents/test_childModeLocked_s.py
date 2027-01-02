"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeLocked
    target = ChildModeTarget()
