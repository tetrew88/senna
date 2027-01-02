"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.interfaceStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceStorageError
    target = InterfaceTarget()
