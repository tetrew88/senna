"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceComparisonErrors.failedCheckProtocolDeviceEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProtocolDeviceEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProtocolDeviceEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProtocolDeviceEquality
    target = ProtocolDeviceTarget()