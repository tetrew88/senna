"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedSaveClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveClass
    target = MainClassTarget()
