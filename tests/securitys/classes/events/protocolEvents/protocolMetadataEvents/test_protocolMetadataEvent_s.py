"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMetadataEvent
    target = ProtocolTarget()