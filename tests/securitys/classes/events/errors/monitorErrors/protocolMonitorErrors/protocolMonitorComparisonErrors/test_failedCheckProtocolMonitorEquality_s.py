"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorComparisonErrors.failedCheckProtocolMonitorEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProtocolMonitorEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProtocolMonitorEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProtocolMonitorEquality
    target = ProtocolMonitorTarget()
