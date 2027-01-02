"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeDisabled
    target = ChildModeTarget()
