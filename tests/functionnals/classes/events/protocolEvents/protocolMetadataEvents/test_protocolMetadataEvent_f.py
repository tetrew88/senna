"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMetadataEvent
    target = ProtocolTarget()