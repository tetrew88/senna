"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStorageEvents.protocolMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorStorageEvent
    target = ProtocolMonitorTarget()
