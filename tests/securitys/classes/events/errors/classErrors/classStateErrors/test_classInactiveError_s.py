"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassInactiveError
    target = MainClassTarget()
