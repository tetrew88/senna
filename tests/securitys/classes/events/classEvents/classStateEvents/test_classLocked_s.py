"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_classLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassLocked
    target = MainClassTarget()
