"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeStateChanged
    target = ChildModeTarget()
