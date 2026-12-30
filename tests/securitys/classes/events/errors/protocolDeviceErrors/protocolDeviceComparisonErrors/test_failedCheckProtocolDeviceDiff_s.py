"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceComparisonErrors.failedCheckProtocolDeviceDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProtocolDeviceDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProtocolDeviceDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProtocolDeviceDiff
    target = ProtocolDeviceTarget()