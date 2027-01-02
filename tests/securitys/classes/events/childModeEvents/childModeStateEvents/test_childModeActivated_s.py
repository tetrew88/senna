"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeActivated
    target = ChildModeTarget()
