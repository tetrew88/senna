"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_classUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassUnlocked
    target = MainClassTarget()
