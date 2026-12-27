"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedUnlockClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockClass
    target = MainClassTarget()
