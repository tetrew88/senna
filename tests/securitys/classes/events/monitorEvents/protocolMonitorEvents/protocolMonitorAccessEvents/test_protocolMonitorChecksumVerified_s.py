"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorAccessEvents.protocolMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorChecksumVerified
    target = ProtocolMonitorTarget()
