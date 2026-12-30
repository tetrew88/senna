"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceComparisonErrors.failedCheckProtocolDeviceEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProtocolDeviceEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProtocolDeviceEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProtocolDeviceEquality
    target = ProtocolDeviceTarget()