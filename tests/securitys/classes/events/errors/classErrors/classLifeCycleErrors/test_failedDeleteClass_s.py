"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classLifeCycleErrors.failedDeleteClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteClass
    target = MainClassTarget()
