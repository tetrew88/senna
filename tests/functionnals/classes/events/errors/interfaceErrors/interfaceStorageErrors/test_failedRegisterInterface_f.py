"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.failedRegisterInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterInterface
    target = InterfaceTarget()
