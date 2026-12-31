"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorUnlocked
    target = ProtocolMonitorTarget()
