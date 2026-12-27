"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassLockedError
    target = MainClassTarget()
