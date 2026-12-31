"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorComparisonErrors.failedCheckProtocolMonitorDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProtocolMonitorDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProtocolMonitorDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProtocolMonitorDiff
    target = ProtocolMonitorTarget()
