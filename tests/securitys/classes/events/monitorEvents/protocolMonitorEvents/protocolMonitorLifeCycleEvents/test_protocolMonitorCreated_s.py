"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorCreated
    target = ProtocolMonitorTarget()
