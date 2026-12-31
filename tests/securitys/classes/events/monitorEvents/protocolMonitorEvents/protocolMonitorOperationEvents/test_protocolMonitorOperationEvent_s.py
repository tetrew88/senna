"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorOperationEvents.protocolMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorOperationEvent
    target = ProtocolMonitorTarget()
