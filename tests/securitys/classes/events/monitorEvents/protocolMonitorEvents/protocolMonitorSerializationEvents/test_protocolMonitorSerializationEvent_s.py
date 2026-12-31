"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorSerializationEvents.protocolMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorSerializationEvent
    target = ProtocolMonitorTarget()
