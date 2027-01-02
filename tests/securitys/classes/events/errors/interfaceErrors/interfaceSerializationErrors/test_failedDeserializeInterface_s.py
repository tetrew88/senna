"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceSerializationErrors.failedDeserializeInterface import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeInterface_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeInterface

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeInterface
    target = InterfaceTarget()
