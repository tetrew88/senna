"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolSerializationErrors.failedSerializeProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeProtocol
    target = ProtocolTarget()