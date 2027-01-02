"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedActivateInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateInterface
    target = InterfaceTarget()
