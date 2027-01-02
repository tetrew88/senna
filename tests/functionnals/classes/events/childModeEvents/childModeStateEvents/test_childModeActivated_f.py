"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeActivated
    target = ChildModeTarget()
