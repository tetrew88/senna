"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStorageErrors.failedLoadClass import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadClass_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadClass

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadClass
    target = MainClassTarget()
