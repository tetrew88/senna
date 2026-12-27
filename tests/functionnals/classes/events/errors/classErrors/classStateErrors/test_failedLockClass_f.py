"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedLockClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockClass
    target = MainClassTarget()
