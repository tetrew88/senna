"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceComparisonErrors.failedCheckProtocolDeviceDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProtocolDeviceDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProtocolDeviceDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProtocolDeviceDiff
    target = ProtocolDeviceTarget()