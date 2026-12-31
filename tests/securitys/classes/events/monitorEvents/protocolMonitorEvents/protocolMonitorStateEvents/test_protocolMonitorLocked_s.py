"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorLocked
    target = ProtocolMonitorTarget()
