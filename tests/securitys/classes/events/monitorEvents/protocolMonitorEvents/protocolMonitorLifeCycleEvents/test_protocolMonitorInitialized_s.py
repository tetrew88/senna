"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorInitialized
    target = ProtocolMonitorTarget()
