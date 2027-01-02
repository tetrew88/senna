"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeCloned
    target = ChildModeTarget()
