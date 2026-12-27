"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.failedInspectClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectClass
    target = MainClassTarget()
