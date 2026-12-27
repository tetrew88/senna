"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedRegisterClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterClass
    target = MainClassTarget()
