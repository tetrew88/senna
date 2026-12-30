"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceUnlocked
    target = ProtocolDeviceTarget()