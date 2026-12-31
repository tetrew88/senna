"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorComparisonEvents.protocolMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorEqualityChecked
    target = ProtocolMonitorTarget()
