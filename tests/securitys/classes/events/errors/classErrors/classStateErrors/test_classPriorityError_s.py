"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassPriorityError
    target = MainClassTarget()
