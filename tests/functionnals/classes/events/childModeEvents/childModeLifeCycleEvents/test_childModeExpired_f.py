"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeExpired
    target = ChildModeTarget()
