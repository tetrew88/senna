"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorMetadataEvent
    target = ProtocolMonitorTarget()
