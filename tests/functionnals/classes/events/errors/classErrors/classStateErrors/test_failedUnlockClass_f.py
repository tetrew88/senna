"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedUnlockClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockClass
    target = MainClassTarget()
