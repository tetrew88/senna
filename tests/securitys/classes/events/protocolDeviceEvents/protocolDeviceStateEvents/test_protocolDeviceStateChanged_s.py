"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceStateChanged
    target = ProtocolDeviceTarget()