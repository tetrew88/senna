"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedUpdateClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateClass
    target = MainClassTarget()
