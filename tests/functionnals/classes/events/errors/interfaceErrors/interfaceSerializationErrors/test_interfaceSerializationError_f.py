"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceSerializationErrors.interfaceSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceSerializationError
    target = InterfaceTarget()
