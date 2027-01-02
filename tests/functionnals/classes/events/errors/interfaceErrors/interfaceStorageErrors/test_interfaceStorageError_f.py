"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStorageErrors.interfaceStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceStorageError
    target = InterfaceTarget()
