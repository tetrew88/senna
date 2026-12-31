"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorExpired
    target = ProtocolMonitorTarget()
