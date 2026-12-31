"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolSerializationEvents.protocolSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolSerializationEvent
    target = ProtocolTarget()