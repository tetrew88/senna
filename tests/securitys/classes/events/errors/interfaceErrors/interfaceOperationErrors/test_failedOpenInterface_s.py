"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceOperationErrors.failedOpenInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedOpenInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedOpenInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedOpenInterface
    target = InterfaceTarget()
