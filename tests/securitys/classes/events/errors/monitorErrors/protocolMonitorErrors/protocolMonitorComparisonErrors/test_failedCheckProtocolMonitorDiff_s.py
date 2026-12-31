"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorComparisonErrors.failedCheckProtocolMonitorDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProtocolMonitorDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProtocolMonitorDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProtocolMonitorDiff
    target = ProtocolMonitorTarget()
