"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedLoadClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadClass
    target = MainClassTarget()
