"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedDisableInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableInterface
    target = InterfaceTarget()
