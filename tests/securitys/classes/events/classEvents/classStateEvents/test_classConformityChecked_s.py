"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_classConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassConformityChecked
    target = MainClassTarget()
