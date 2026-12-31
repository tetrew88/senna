"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolSerializationErrors.failedSerializeProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeProtocol
    target = ProtocolTarget()