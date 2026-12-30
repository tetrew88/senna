"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceAccessEvents.protocolDeviceAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceAccessEvent
    target = ProtocolDeviceTarget()