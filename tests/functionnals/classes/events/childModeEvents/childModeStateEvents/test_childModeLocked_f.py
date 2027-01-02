"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeLocked
    target = ChildModeTarget()
