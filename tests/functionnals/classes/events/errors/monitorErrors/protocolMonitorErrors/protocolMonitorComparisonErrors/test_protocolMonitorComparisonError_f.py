"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorComparisonErrors.protocolMonitorComparisonError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorComparisonError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorComparisonError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorComparisonError
    target = ProtocolMonitorTarget()
