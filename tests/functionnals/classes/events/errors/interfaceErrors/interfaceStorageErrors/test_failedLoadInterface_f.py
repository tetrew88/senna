"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.failedLoadInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadInterface
    target = InterfaceTarget()
