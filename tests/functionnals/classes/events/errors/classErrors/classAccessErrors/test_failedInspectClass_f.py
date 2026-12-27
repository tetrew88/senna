"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.failedInspectClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectClass
    target = MainClassTarget()
