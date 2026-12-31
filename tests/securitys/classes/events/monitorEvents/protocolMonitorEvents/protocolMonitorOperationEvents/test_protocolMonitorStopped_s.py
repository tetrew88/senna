"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorOperationEvents.protocolMonitorStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorStopped
    target = ProtocolMonitorTarget()
