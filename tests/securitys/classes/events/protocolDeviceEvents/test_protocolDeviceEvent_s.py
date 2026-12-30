"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceEvent
    target = ProtocolDeviceTarget()