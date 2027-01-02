"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.failedUnregisterInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterInterface
    target = InterfaceTarget()
