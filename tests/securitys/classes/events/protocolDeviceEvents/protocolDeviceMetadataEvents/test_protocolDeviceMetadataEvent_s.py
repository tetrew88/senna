"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceMetadataEvent
    target = ProtocolDeviceTarget()