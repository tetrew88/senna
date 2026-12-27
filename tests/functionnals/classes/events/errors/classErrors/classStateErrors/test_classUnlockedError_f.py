"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassUnlockedError
    target = MainClassTarget()
