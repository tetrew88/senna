"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedSaveClass import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveClass_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveClass

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveClass
    target = MainClassTarget()
