"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_childModeConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ChildModeConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ChildModeConformityChecked
    target = ChildModeTarget()
