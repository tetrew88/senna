"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedDisableClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableClass
    target = MainClassTarget()
