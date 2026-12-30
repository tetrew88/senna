"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceSerializationEvents.protocolDeviceSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceSerializationEvent
    target = ProtocolDeviceTarget()