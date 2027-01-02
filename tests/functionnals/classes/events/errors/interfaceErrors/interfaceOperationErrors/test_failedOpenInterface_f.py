"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceOperationErrors.failedOpenInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedOpenInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedOpenInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedOpenInterface
    target = InterfaceTarget()
