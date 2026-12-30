"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceActivated
    target = ProtocolDeviceTarget()