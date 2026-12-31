"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorComparisonErrors.failedCheckProtocolMonitorEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProtocolMonitorEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProtocolMonitorEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProtocolMonitorEquality
    target = ProtocolMonitorTarget()
