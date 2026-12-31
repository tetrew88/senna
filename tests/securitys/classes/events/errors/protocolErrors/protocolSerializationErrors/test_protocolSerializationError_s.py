"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolSerializationErrors.protocolSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolSerializationError
    target = ProtocolTarget()