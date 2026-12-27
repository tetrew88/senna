"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassStateError
    target = MainClassTarget()
