"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.failedRegisterInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterInterface
    target = InterfaceTarget()
