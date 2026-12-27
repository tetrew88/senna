"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedUnregisterClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterClass
    target = MainClassTarget()
