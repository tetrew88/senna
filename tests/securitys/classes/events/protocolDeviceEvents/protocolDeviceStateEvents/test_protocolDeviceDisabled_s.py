"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceDisabled
    target = ProtocolDeviceTarget()