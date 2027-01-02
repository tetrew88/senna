"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeAccessEvents.childModeInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeInspected
    target = ChildModeTarget()
