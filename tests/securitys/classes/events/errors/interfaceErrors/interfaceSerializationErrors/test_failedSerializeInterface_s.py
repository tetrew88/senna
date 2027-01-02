"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceSerializationErrors.failedSerializeInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeInterface
    target = InterfaceTarget()
