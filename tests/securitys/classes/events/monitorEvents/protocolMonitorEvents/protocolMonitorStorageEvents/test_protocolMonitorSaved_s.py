"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStorageEvents.protocolMonitorSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorSaved
    target = ProtocolMonitorTarget()
