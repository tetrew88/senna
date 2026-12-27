"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_classLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassLocked
    target = MainClassTarget()
