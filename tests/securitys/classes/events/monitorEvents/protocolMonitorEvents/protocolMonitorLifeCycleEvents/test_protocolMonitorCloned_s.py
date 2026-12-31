"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorCloned
    target = ProtocolMonitorTarget()
