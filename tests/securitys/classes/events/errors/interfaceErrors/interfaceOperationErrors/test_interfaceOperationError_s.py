"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceOperationErrors.interfaceOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceOperationError
    target = InterfaceTarget()
