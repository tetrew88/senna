"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_classUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassUnlocked
    target = MainClassTarget()
