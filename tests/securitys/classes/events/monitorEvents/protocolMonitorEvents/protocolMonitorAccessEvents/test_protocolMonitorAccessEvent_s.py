"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorAccessEvents.protocolMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorAccessEvent
    target = ProtocolMonitorTarget()
