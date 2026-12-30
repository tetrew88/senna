"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceMetadataEvent
    target = ProtocolDeviceTarget()