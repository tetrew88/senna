"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.failedSaveInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveInterface
    target = InterfaceTarget()
