"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorComparisonErrors.protocolMonitorComparisonError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorComparisonError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorComparisonError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorComparisonError
    target = ProtocolMonitorTarget()
