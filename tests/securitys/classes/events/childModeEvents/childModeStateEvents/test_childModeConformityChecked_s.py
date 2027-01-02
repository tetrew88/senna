"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_childModeConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ChildModeConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ChildModeConformityChecked
    target = ChildModeTarget()
