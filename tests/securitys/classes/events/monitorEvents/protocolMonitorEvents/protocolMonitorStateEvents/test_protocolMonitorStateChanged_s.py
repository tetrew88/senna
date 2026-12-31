"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorStateChanged
    target = ProtocolMonitorTarget()
