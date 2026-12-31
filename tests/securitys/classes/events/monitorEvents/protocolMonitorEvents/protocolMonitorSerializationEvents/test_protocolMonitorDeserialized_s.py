"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorSerializationEvents.protocolMonitorDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorDeserialized
    target = ProtocolMonitorTarget()
