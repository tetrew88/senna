"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceStateEvent
    target = ProtocolDeviceTarget()