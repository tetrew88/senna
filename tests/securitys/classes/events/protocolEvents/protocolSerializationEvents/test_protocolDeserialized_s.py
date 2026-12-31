"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolSerializationEvents.protocolDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeserialized
    target = ProtocolTarget()