"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.classLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassLockedError
    target = MainClassTarget()
