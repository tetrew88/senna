"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedChangeInterfaceState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeInterfaceState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeInterfaceState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeInterfaceState
    target = InterfaceTarget()
