"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedChangeInterfaceState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeInterfaceState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeInterfaceState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeInterfaceState
    target = InterfaceTarget()
