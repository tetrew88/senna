"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.failedSaveInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveInterface
    target = InterfaceTarget()
