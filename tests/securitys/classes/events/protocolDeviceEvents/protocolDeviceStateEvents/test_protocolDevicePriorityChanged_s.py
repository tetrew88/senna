"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDevicePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDevicePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDevicePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDevicePriorityChanged
    target = ProtocolDeviceTarget()