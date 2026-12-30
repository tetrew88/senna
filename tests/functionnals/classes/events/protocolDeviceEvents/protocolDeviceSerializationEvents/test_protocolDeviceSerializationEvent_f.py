"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceSerializationEvents.protocolDeviceSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceSerializationEvent
    target = ProtocolDeviceTarget()