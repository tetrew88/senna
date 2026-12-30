"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceOperationEvent
    target = ProtocolDeviceTarget()