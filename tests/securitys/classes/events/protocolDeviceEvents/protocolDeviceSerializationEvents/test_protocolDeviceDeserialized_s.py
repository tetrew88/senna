"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceSerializationEvents.protocolDeviceDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceDeserialized
    target = ProtocolDeviceTarget()