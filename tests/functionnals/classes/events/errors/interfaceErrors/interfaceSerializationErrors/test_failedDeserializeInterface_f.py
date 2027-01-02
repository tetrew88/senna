"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceSerializationErrors.failedDeserializeInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeInterface
    target = InterfaceTarget()
