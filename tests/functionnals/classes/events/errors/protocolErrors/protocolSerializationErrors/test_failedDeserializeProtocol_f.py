"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolSerializationErrors.failedDeserializeProtocol import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeProtocol_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeProtocol

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeProtocol
    target = ProtocolTarget()