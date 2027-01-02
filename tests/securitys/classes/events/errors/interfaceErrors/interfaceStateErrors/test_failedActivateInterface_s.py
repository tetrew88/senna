"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedActivateInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateInterface
    target = InterfaceTarget()
