"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedUnlockInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockInterface
    target = InterfaceTarget()
