"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStorageEvents.protocolMonitorUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorUnregistered
    target = ProtocolMonitorTarget()
