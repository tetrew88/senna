"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedCreateClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateClass
    target = MainClassTarget()
