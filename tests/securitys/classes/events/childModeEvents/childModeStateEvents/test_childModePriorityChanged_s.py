"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModePriorityChanged
    target = ChildModeTarget()
