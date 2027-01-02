"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedLockInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockInterface
    target = InterfaceTarget()
