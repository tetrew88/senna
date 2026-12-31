"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorPriorityChanged
    target = ProtocolMonitorTarget()
