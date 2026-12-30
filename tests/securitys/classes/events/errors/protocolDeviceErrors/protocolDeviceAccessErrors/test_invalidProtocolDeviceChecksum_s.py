"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.invalidProtocolDeviceChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidProtocolDeviceChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidProtocolDeviceChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidProtocolDeviceChecksum
    target = ProtocolDeviceTarget()