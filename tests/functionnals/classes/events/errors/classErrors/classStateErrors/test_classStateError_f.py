"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassStateError
    target = MainClassTarget()
