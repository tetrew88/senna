"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorComparisonEvents.protocolMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorDiffChecked
    target = ProtocolMonitorTarget()
