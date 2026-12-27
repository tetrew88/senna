"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedActivateClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateClass
    target = MainClassTarget()
