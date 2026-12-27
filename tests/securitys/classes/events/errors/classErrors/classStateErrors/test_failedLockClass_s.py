"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedLockClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockClass
    target = MainClassTarget()
