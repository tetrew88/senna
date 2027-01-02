"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModePriorityChanged
    target = ChildModeTarget()
