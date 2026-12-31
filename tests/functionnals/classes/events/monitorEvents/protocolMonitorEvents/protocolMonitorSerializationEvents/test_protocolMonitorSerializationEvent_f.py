"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorSerializationEvents.protocolMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorSerializationEvent
    target = ProtocolMonitorTarget()
