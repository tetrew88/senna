"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.failedLoadInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadInterface
    target = InterfaceTarget()
