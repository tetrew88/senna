"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorSerializationEvents.protocolMonitorSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorSerialized
    target = ProtocolMonitorTarget()
