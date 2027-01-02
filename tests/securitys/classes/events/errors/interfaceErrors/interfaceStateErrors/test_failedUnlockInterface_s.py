"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedUnlockInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockInterface
    target = InterfaceTarget()
