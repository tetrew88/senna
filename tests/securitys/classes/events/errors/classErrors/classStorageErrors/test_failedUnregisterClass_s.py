"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedUnregisterClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterClass
    target = MainClassTarget()
