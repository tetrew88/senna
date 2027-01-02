"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceSerializationErrors.interfaceSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceSerializationError
    target = InterfaceTarget()
