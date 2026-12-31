"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorAccessEvents.protocolMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorChecksumVerified
    target = ProtocolMonitorTarget()
