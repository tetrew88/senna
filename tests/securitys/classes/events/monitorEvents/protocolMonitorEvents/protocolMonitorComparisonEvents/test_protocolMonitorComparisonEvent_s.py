"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorComparisonEvents.protocolMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorComparisonEvent
    target = ProtocolMonitorTarget()
