"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceOperationErrors.interfaceOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceOperationError
    target = InterfaceTarget()
