"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedRegisterClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterClass
    target = MainClassTarget()
