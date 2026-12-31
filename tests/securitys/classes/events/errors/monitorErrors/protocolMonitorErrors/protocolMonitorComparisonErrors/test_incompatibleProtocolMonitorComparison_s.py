"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorComparisonErrors.incompatibleProtocolMonitorComparison import *
from tests.commons.commonTargetEventTests_s import *

class Test_incompatibleProtocolMonitorComparison_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the IncompatibleProtocolMonitorComparison

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = IncompatibleProtocolMonitorComparison
    target = ProtocolMonitorTarget()
