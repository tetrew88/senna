"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceOperationErrors.failedCloseInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloseInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloseInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloseInterface
    target = InterfaceTarget()
