"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolSerializationEvents.protocolSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolSerialized
    target = ProtocolTarget()