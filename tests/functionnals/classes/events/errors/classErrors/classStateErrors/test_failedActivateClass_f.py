"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedActivateClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateClass
    target = MainClassTarget()
