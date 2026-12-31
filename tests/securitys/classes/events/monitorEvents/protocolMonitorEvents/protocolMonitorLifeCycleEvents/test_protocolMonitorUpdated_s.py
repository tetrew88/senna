"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorUpdated
    target = ProtocolMonitorTarget()
