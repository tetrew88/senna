"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.failedCheckProtocolDeviceChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProtocolDeviceChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProtocolDeviceChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProtocolDeviceChecksum
    target = ProtocolDeviceTarget()