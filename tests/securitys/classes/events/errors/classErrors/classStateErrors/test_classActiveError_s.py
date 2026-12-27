"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassActiveError
    target = MainClassTarget()
