"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorMetadataEvents.protocolMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorMetadataEvent
    target = ProtocolMonitorTarget()
