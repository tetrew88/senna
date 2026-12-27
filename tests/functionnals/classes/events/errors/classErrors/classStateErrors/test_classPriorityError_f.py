"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassPriorityError
    target = MainClassTarget()
