"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceAccessEvents.protocolDeviceChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceChecksumVerified
    target = ProtocolDeviceTarget()