"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorStateEvent
    target = ProtocolMonitorTarget()
