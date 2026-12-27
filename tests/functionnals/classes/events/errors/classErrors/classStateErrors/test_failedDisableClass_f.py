"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedDisableClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableClass
    target = MainClassTarget()
