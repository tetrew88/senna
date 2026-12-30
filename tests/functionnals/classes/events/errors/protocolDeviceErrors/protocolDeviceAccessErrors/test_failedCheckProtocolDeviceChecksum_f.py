"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.failedCheckProtocolDeviceChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProtocolDeviceChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProtocolDeviceChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProtocolDeviceChecksum
    target = ProtocolDeviceTarget()