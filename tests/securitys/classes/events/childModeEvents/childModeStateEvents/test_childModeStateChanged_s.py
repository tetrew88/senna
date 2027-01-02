"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeStateChanged
    target = ChildModeTarget()
