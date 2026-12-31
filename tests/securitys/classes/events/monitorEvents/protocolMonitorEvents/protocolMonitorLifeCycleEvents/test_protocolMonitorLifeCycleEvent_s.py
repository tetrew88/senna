"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorLifeCycleEvent
    target = ProtocolMonitorTarget()
