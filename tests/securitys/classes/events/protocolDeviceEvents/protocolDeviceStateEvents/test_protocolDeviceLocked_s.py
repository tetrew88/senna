"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceLocked
    target = ProtocolDeviceTarget()