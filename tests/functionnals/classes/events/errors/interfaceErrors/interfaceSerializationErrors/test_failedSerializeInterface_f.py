"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceSerializationErrors.failedSerializeInterface import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeInterface_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeInterface

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeInterface
    target = InterfaceTarget()
