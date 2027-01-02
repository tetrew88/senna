"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.failedUnregisterInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterInterface
    target = InterfaceTarget()
