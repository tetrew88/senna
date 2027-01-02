"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeUnlocked
    target = ChildModeTarget()
