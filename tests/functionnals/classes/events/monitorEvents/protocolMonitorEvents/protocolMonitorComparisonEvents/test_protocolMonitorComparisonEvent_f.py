"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorComparisonEvents.protocolMonitorComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorComparisonEvent
    target = ProtocolMonitorTarget()
