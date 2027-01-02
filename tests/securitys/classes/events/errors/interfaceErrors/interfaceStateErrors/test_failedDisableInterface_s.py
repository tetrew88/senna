"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedDisableInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableInterface
    target = InterfaceTarget()
