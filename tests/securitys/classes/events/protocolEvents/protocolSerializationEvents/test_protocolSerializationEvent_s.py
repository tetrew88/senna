"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolSerializationEvents.protocolSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolSerializationEvent
    target = ProtocolTarget()