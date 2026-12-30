"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceSerializationEvents.protocolDeviceSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceSerialized
    target = ProtocolDeviceTarget()