"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedLockInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockInterface
    target = InterfaceTarget()
