"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_classConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassConformityChecked
    target = MainClassTarget()
