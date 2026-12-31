"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorAccessEvents.protocolMonitorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorInspected
    target = ProtocolMonitorTarget()
