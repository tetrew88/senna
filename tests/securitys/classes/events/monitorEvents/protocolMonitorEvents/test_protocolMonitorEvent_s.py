"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorEvent
    target = ProtocolMonitorTarget()
