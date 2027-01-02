"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceOperationErrors.failedCloseInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloseInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloseInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloseInterface
    target = InterfaceTarget()
