"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolSerializationErrors.failedDeserializeProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeProtocol
    target = ProtocolTarget()